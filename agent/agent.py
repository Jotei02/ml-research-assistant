# agent/agent.py

import os
import re
import logging

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# AgentExecutor moved packages in LangChain 1.x; try both.
try:
    from langchain.agents import create_tool_calling_agent, AgentExecutor
except ImportError:
    from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

from agent.prompts import SYSTEM_PROMPT
from agent.tools import TOOLS, search_local_papers, ALLOW_INGEST

logger = logging.getLogger(__name__)

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")      # "ollama" | "openai"
# OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:4b-instruct")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3.6:27b")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# def _build_llm():
#     if LLM_PROVIDER == "openai":
#         from langchain_openai import ChatOpenAI
#         return ChatOpenAI(model=OPENAI_MODEL, temperature=0)
#     from langchain_ollama import ChatOllama
#     return ChatOllama(model=OLLAMA_MODEL, temperature=0)

def _build_llm():
    if LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=OPENAI_MODEL, temperature=0)
    from langchain_ollama import ChatOllama
    kwargs = dict(
        model=OLLAMA_MODEL,
        temperature=0,
        num_ctx=int(os.getenv("OLLAMA_NUM_CTX", "16384")),  # room for 8 chunks
    )
    if "gpt-oss" in OLLAMA_MODEL:
        kwargs["reasoning"] = True
    elif "qwen3" in OLLAMA_MODEL:
        kwargs["reasoning"] = os.getenv("OLLAMA_THINK", "0") == "1"   # thinking off: ~10x faster
    return ChatOllama(**kwargs)


_executor = None

def _get_executor() -> AgentExecutor:
    global _executor
    if _executor is None:
        prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder("chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder("agent_scratchpad"),
        ])
        agent = create_tool_calling_agent(_build_llm(), TOOLS, prompt)
        _executor = AgentExecutor(
            agent=agent,
            tools=TOOLS,
            max_iterations=6,
            return_intermediate_steps=True,
            handle_parsing_errors=True,
            verbose=False,
        )
    return _executor


_SOURCE_RE = re.compile(r"^\[\d+\] (.+?) \(arXiv:([^)]+)\) — (.+)$", re.MULTILINE)
_INTENT_RE = re.compile(r"\b(let me|i will|i'll)\s+(now\s+)?(search|look for|find)\b", re.I)
_SMALLTALK_RE = re.compile(r"^\s*(hi|hello|hey|thanks|thank you|good (morning|evening))\b", re.I)
_ADD_INTENT_RE = re.compile(r"\b(add|ingest|index)\b", re.I)
_NUM_RE = re.compile(r"\b\d+\.\d+\b|\b\d{2,}\b")


# ── Conversation memory ──────────────────────────────────────────────────────
MAX_TURNS = 3            # turns of history passed to the agent
MAX_ANSWER_CHARS = 1500  # truncate past answers so history + 8 chunks fit in num_ctx

_CONDENSE_PROMPT = """Conversation so far:
{history}

Last user message: {question}

Rewrite the last user message as a standalone search question that includes all the
context it needs from the conversation (the paper, signal, method or quantity it refers
to). If it is already standalone, return it unchanged. Return only the question."""


def _history_messages(history) -> list:
    from langchain_core.messages import HumanMessage, AIMessage
    msgs = []
    for user, answer in (history or [])[-MAX_TURNS:]:
        msgs += [HumanMessage(user), AIMessage(answer[:MAX_ANSWER_CHARS])]
    return msgs


def _condense(question: str, history) -> str:
    """Turn a follow-up ("what about diastolic?") into a standalone search query.
    Needed because local retrieval runs in code before the agent sees the history."""
    if not history:
        return question
    convo = "\n".join(f"User: {u}\nAssistant: {a[:600]}" for u, a in history[-MAX_TURNS:])
    try:
        out = _build_llm().invoke(_CONDENSE_PROMPT.format(history=convo, question=question)).content
        if isinstance(out, list):
            out = "".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in out)
        out = out.strip().strip('"').strip()
        return out if 0 < len(out) < 400 else question
    except Exception:  # noqa: BLE001  fall back to the raw message
        logger.exception("condense failed")
        return question


def _run(agent_input: str, history=None) -> dict:
    payload = {"input": agent_input}
    if history:
        payload["chat_history"] = _history_messages(history)
    result = _get_executor().invoke(payload)

    tools_used, sources, observations = [], [], []
    for action, observation in result["intermediate_steps"]:
        tools_used.append(action.tool)
        observations.append(str(observation))
        if action.tool == "search_local_papers":
            for title, pid, section in _SOURCE_RE.findall(str(observation)):
                entry = {"paper_id": pid, "title": title, "section": section}
                if entry not in sources:
                    sources.append(entry)

    answer = result["output"]
    if answer.strip().startswith("Agent stopped due to"):
        # AgentExecutor ran out of steps: say so instead of passing the stub on as an answer.
        logger.warning("Agent hit max_iterations after tools: %s", tools_used)
        answer = ("I could not finish this answer within the step limit "
                  f"(tools tried: {', '.join(tools_used) or 'none'}). "
                  "Try a narrower question, or ask about one paper at a time.")
        return {"answer": answer, "tools_used": tools_used, "sources": sources,
                "context": "\n".join(observations), "stopped": True}
    return {"answer": answer, "tools_used": tools_used,
            "sources": sources, "context": "\n".join(observations)}


def _ungrounded_numbers(answer: str, context: str) -> list[str]:
    """Numbers in the answer that appear nowhere in the question or retrieved text."""
    known = set(_NUM_RE.findall(context))
    return sorted({n for n in _NUM_RE.findall(answer) if n not in known})


def ask(question: str, history=None) -> dict:
    """Returns {answer, tools_used, sources, search_query}.

    history: optional list of (user_message, assistant_answer) tuples from earlier turns.
    With history, a follow-up is first rewritten into a standalone search query."""
    # Ingestion is only allowed if the user's message asks for it (enforced in code).
    token = ALLOW_INGEST.set(bool(_ADD_INTENT_RE.search(question)))
    try:
        # Guaranteed retrieval: local search always runs first, in code.
        local_obs, agent_input, search_query = "", question, question
        if not _SMALLTALK_RE.match(question):
            search_query = _condense(question, history)
            local_obs = search_local_papers.invoke({"query": search_query})
            standalone = (f"Standalone version used for search: {search_query}\n\n"
                          if search_query != question else "")
            agent_input = (
                f"User question: {question}\n\n{standalone}"
                "Local knowledge base search (already done for this question):\n"
                f"{local_obs}"
            )

        out = _run(agent_input, history)

        # Small models sometimes say "let me search..." instead of calling the tool.
        if _INTENT_RE.search(out["answer"]) and "search_arxiv" not in out["tools_used"]:
            retry = _run(
                f"{agent_input}\n\nThe local papers don't fully cover this. Call "
                "search_arxiv now with 3-5 keywords instead of describing what you will do.",
                history)
            retry["tools_used"] = out["tools_used"] + retry["tools_used"]
            retry["context"] = out["context"] + "\n" + retry["context"]
            out = retry

        # Numeric grounding guard: every number in the answer must appear in the
        # question or in something a tool returned.
        past = "\n".join(f"{u}\n{a}" for u, a in (history or [])[-MAX_TURNS:])
        context = f"{past}\n{question}\n{local_obs}\n{out['context']}"
        bad = _ungrounded_numbers(out["answer"], context)
        if bad and not out.get("stopped"):
            logger.warning("Ungrounded numbers in answer: %s", bad)
            # Give the rewrite ALL tool output (incl. ArXiv), not only the local search,
            # so correctly sourced numbers are not dropped.
            tool_ctx = f"\n\nOther tool results:\n{out['context']}" if out["context"] else ""
            fixed = _run(
                f"{agent_input}{tool_ctx}\n\nYour previous answer was:\n{out['answer']}\n\n"
                f"It contained numbers that do not appear in the retrieved text: {', '.join(bad)}. "
                "Rewrite it using only facts and numbers that appear in the retrieved text. "
                "For anything the text does not cover, say so. Do not call any tools.",
                history)
            fixed["tools_used"] = out["tools_used"] + fixed["tools_used"]
            fixed["context"] = out["context"] + "\n" + fixed["context"]
            out = fixed
            still_bad = _ungrounded_numbers(out["answer"], f"{context}\n{out['context']}")
            if still_bad:
                out["answer"] += ("\n\n(Note: these figures could not be verified against "
                                  f"the retrieved text: {', '.join(still_bad)})")
    finally:
        ALLOW_INGEST.reset(token)

    if local_obs:
        out["tools_used"] = ["search_local_papers"] + out["tools_used"]
        for title, pid, section in _SOURCE_RE.findall(local_obs):
            entry = {"paper_id": pid, "title": title, "section": section}
            if entry not in out["sources"]:
                out["sources"].append(entry)

    return {"answer": out["answer"], "tools_used": out["tools_used"], "sources": out["sources"],
            "search_query": search_query}