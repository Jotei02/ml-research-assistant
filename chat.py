#!/usr/bin/env python
"""
Terminal chat with the research assistant. Follow-up questions use the conversation.

  python chat.py

Commands: /sources (sources of the last answer)  /reset (forget the conversation)  /quit
Config comes from the same env vars as agent.agent (OLLAMA_MODEL, EMBED_BACKEND, ...).
"""
import logging
import os
import sys
import warnings

warnings.filterwarnings("ignore")
logging.basicConfig(level=logging.ERROR)
for _name in ("httpx", "httpcore", "urllib3", "arxiv", "sentence_transformers",
              "chromadb", "filelock", "huggingface_hub", "agent.agent"):
    logging.getLogger(_name).setLevel(logging.ERROR)


def print_sources(sources: list[dict]) -> None:
    if not sources:
        print("  (no local sources)")
    for i, s in enumerate(sources, 1):
        print(f"  [{i}] {s['title'][:80]} (arXiv:{s.get('paper_id', '?')}) — {s['section'][:50]}")


def main() -> int:
    from agent.agent import ask, OLLAMA_MODEL
    from ingestion.embedder import list_indexed_papers

    print(f"Research assistant · {OLLAMA_MODEL} · {len(list_indexed_papers())} papers. "
          "Commands: /sources /reset /quit")
    history, last = [], None
    while True:
        try:
            q = input("\nYou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if not q:
            continue
        if q in ("/quit", "/exit"):
            return 0
        if q == "/reset":
            history, last = [], None
            print("(conversation cleared)")
            continue
        if q == "/sources":
            print_sources(last["sources"] if last else [])
            continue

        print("(thinking…)", end="\r", flush=True)
        try:
            last = ask(q, history=history)
        except KeyboardInterrupt:
            print("(interrupted)")
            continue
        except Exception as e:  # noqa: BLE001
            print(f"Error: {e}")
            continue
        if last.get("search_query") and last["search_query"] != q:
            print(f"(searched: {last['search_query']})")
        print(f"\nAssistant> {last['answer']}\n")
        print_sources(last["sources"][:8])
        tools = [t for t in last["tools_used"] if t != "search_local_papers"]
        if tools:
            print(f"  tools: {', '.join(tools)}")
        history.append((q, last["answer"]))


if __name__ == "__main__":
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    sys.exit(main())
