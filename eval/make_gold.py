# eval/make_gold.py
"""
Build a gold question set from the chunks already in ChromaDB.

  python -m eval.make_gold generate --max-total 80    # LLM writes candidate Q/A pairs
  python -m eval.make_gold review                     # keep / edit / reject, ~20 s each
  python -m eval.make_gold stats                      # what you have so far

Corpus v2 (the 22 added papers; separate files, the original gold set is untouched):
  python -m eval.make_gold --set v2 generate --chroma-dir data/chroma50 --papers data/corpus_v2.txt
  python -m eval.make_gold --set v2 judge --models gemma4:26b,gpt-oss:20b   # kept only if both keep

Files (all under eval/):
  gold_candidates.jsonl   every valid candidate, status = pending | kept | rejected
  gold_done_chunks.txt    chunk ids already sent to the LLM (so generate can resume)
  gold.jsonl              final kept pairs: the gold set

Each gold row is labelled by its EVIDENCE QUOTE, not by chunk id. A retrieved chunk
is "relevant" if the quote appears in it, so the labels survive re-chunking.

Env: LLM_PROVIDER=ollama|openai (default ollama), OLLAMA_MODEL (default qwen3.6:27b),
     OPENAI_MODEL (default gpt-4o-mini), OLLAMA_NUM_CTX (default 8192).
"""

import argparse
import json
import os
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROMA_DIR = ROOT / "data" / "chroma"
COLLECTION = "ml_papers"

EVAL_DIR = Path(__file__).resolve().parent
CANDIDATES = EVAL_DIR / "gold_candidates.jsonl"
DONE = EVAL_DIR / "gold_done_chunks.txt"
GOLD = EVAL_DIR / "gold.jsonl"

TYPES = {"factual", "definition", "method", "result", "reasoning"}
MIN_CHUNK_CHARS = 300          # skip tiny chunks, nothing worth asking
MAX_CHUNK_CHARS = 6000         # keep the prompt inside the context window

PROMPT = '''You are helping build an evaluation set for a question-answering system over
research papers. Below is ONE section of ONE paper. Write questions that a
researcher could ask without having read this section, and that THIS section
answers.

PAPER TITLE: {title}
SECTION: {section}
SECTION TEXT:
"""
{text}
"""

Write {n} question-answer pairs. Rules:

1. The answer must be fully supported by the section text, so it can be checked
   against the "evidence" sentence. But write the question the way a researcher
   would ask about the TOPIC (a method, a finding, a definition, a reason), not
   as a quiz about this passage. Prefer questions worth asking over incidental
   details (number of trials, file formats, minor settings). Never mention "the
   text", "the section" or "the passage".
2. Do NOT copy phrases from the text into the question. Rephrase using
   different words, so the question can't be answered by keyword matching.
   Write it the way a person who hasn't read the paper would ask.
3. The question must make sense on its own. If it is about something specific to
   this paper (its dataset, model, setup, numbers or results), identify the paper
   in your OWN words by its topic or method, for example "In the study that
   estimates systolic blood pressure from ECG and PPG during surgery, ...".
   Do not copy the title: it may be garbled. The knowledge base holds many
   papers, so a bare "the model" or "the refined step" is ambiguous. Never write
   "this paper", "the authors" or "the study" without saying which one.
4. "answer" is 1-2 sentences, written from the text only. Do not add outside
   knowledge.
5. "evidence" is the single sentence from the section text that best supports
   the answer, copied EXACTLY, character for character. Do not shorten, fix or
   reword it.
6. Vary the types across the pairs. Choose from:
   - factual: a number, count or named item (for example how many subjects)
   - definition: what a term or quantity means
   - method: how something was done or measured
   - result: what was found
   - reasoning: why a choice was made or what a result implies
7. Skip a type if the section does not support it. If the section has nothing
   worth asking (for example only boilerplate), return [].
8. Do not write yes/no questions.

Return ONLY a JSON list, with no other text:
[
  {{
    "question": "...",
    "answer": "...",
    "evidence": "...",
    "type": "factual|definition|method|result|reasoning"
  }}
]
'''

# ── helpers ──────────────────────────────────────────────────────────────────

def norm(s: str) -> str:
    """Collapse whitespace and unify quotes/dashes so the substring check is not
    defeated by cosmetic differences."""
    s = (s.replace("’", "'").replace("‘", "'")
          .replace("“", '"').replace("”", '"')
          .replace("–", "-").replace("—", "-"))
    return re.sub(r"\s+", " ", s).strip()


def parse_json_list(raw: str):
    """Pull a JSON list out of a model reply (handles code fences and chatter)."""
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.I)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        m = re.search(r"\[.*\]", raw, re.S)
        if not m:
            return None
        try:
            data = json.loads(m.group(0))
        except json.JSONDecodeError:
            return None
    return data if isinstance(data, list) else None


def valid_pairs(pairs, chunk_text: str):
    """Keep only well-formed pairs whose evidence is an exact quote of the chunk."""
    text = norm(chunk_text)
    out = []
    for p in pairs or []:
        if not isinstance(p, dict):
            continue
        q, a, ev = (str(p.get(k, "")).strip() for k in ("question", "answer", "evidence"))
        typ = str(p.get("type", "")).strip().lower()
        if not (q and a and ev) or len(ev) < 20:
            continue
        if norm(ev) not in text:
            continue                       # invented or altered quote
        out.append({"question": q, "answer": a, "evidence": ev,
                    "type": typ if typ in TYPES else "factual"})
    return out


def read_jsonl(path: Path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def write_jsonl(path: Path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def append_jsonl(path: Path, rows):
    with path.open("a") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def use_set(name: str | None):
    """--set v2 -> gold_v2_candidates.jsonl / gold_v2_done_chunks.txt / gold_v2.jsonl."""
    global CANDIDATES, DONE, GOLD
    if name:
        CANDIDATES = EVAL_DIR / f"gold_{name}_candidates.jsonl"
        DONE = EVAL_DIR / f"gold_{name}_done_chunks.txt"
        GOLD = EVAL_DIR / f"gold_{name}.jsonl"


def read_ids(path: str) -> set[str]:
    return {l.split("#")[0].strip() for l in Path(path).read_text().splitlines()
            if l.split("#")[0].strip()}


def load_chunks(chroma_dir: str | None = None):
    import chromadb
    from chromadb.config import Settings
    client = chromadb.PersistentClient(path=str(chroma_dir or CHROMA_DIR),
                                       settings=Settings(anonymized_telemetry=False))
    col = client.get_collection(COLLECTION)
    res = col.get(include=["documents", "metadatas"])
    chunks = []
    for cid, doc, meta in zip(res["ids"], res["documents"], res["metadatas"]):
        chunks.append({"chunk_id": cid, "text": doc, **{k: meta.get(k) for k in
                       ("paper_id", "title", "section", "chunk_index")}})
    return chunks


def build_llm():
    if os.getenv("LLM_PROVIDER", "ollama") == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    from langchain_ollama import ChatOllama
    model = os.getenv("OLLAMA_MODEL", "qwen3.6:27b")
    kwargs = dict(model=model, temperature=0,
                  num_ctx=int(os.getenv("OLLAMA_NUM_CTX", "8192")))
    if "gpt-oss" in model:
        kwargs["reasoning"] = True
    elif "qwen3" in model:
        kwargs["reasoning"] = os.getenv("OLLAMA_THINK", "0") == "1"   # thinking off: ~10x faster
    return ChatOllama(**kwargs)


def call_llm(llm, prompt: str) -> str:
    out = llm.invoke(prompt).content
    if isinstance(out, list):              # some providers return content blocks
        out = "".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in out)
    return out


# ── generate ─────────────────────────────────────────────────────────────────

def cmd_generate(args, llm=None):
    chunks = [c for c in load_chunks(getattr(args, "chroma_dir", None))
              if len(c["text"]) >= MIN_CHUNK_CHARS]
    if getattr(args, "papers", None):
        want = read_ids(args.papers)
        chunks = [c for c in chunks if c["paper_id"] in want]
    done = set(DONE.read_text().split()) if DONE.exists() else set()
    todo = [c for c in chunks if c["chunk_id"] not in done]
    random.Random(args.seed).shuffle(todo)   # spread across papers and sections
    llm = llm or build_llm()

    existing = read_jsonl(CANDIDATES)
    n_made = len(existing)
    print(f"{len(chunks)} usable chunks, {len(todo)} not yet processed, "
          f"{n_made} candidates so far")

    def gen(c):
        prompt = PROMPT.format(title=c["title"], section=c["section"],
                               text=c["text"][:MAX_CHUNK_CHARS], n=args.per_chunk)
        pairs = None
        for _ in range(2):                    # one retry on unparsable output
            try:
                pairs = parse_json_list(call_llm(llm, prompt))
            except Exception as e:
                print(f"  LLM error on {c['chunk_id']}: {e}", file=sys.stderr)
            if pairs is not None:
                break
        return c, pairs

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(args.workers) as ex:
        for start in range(0, len(todo), args.workers):
            if n_made >= args.max_total:
                break
            for c, pairs in ex.map(gen, todo[start:start + args.workers]):
                good = valid_pairs(pairs, c["text"])
                rows = [{
                    "id": f"{c['chunk_id']}#{i}", "paper_id": c["paper_id"], "title": c["title"],
                    "section": c["section"], "chunk_id": c["chunk_id"], **p, "status": "pending",
                } for i, p in enumerate(good)]
                append_jsonl(CANDIDATES, rows)
                with DONE.open("a") as f:
                    f.write(c["chunk_id"] + "\n")
                n_made += len(rows)
                print(f"  {c['chunk_id']:<22} {len(good)}/{len(pairs or [])} valid  "
                      f"(total {n_made})", flush=True)
    print(f"Done. Run: python -m eval.make_gold review")


# ── review ───────────────────────────────────────────────────────────────────

def sync_gold(rows):
    """gold.jsonl = everything marked kept, in the shape the eval scripts need."""
    keep = [{k: r[k] for k in ("id", "paper_id", "title", "section", "question",
                               "answer", "evidence", "type")}
            for r in rows if r["status"] == "kept"]
    write_jsonl(GOLD, keep)
    return len(keep)


def cmd_review(args):
    rows = read_jsonl(CANDIDATES)
    pending = [r for r in rows if r["status"] == getattr(args, "status", "pending")]
    if not pending:
        print("Nothing pending.")
        return
    print(f"{len(pending)} pending.  [k]eep  [e]dit question/answer  [r]eject  "
          f"[s]kip  [q]uit\n")
    for i, r in enumerate(pending, 1):
        print("-" * 78)
        print(f"({i}/{len(pending)})  {r['title'][:60]}  |  {r['section']}  |  {r['type']}")
        print(f"Q: {r['question']}")
        print(f"A: {r['answer']}")
        print(f"EVIDENCE: {r['evidence']}")
        while True:
            k = input("> ").strip().lower()
            if k == "k":
                r["status"] = "kept"
            elif k == "r":
                r["status"] = "rejected"
            elif k == "e":
                q = input(f"  question [{r['question']}]: ").strip()
                a = input(f"  answer   [{r['answer']}]: ").strip()
                r["question"] = q or r["question"]
                r["answer"] = a or r["answer"]
                r["status"] = "kept"
            elif k == "s":
                pass
            elif k == "q":
                write_jsonl(CANDIDATES, rows)
                print(f"Saved. {sync_gold(rows)} in gold.jsonl")
                return
            else:
                continue
            break
        write_jsonl(CANDIDATES, rows)         # save after every decision
    print(f"Saved. {sync_gold(rows)} in gold.jsonl")


# ── judge (auto-filter before human spot-check) ─────────────────────────────

JUDGE_PROMPT = """You screen questions for a retrieval evaluation set. The knowledge base has
~28 research papers on physiological signals (BCG, ECG, PPG, blood pressure, PTT/PAT).

QUESTION: {question}
ANSWER: {answer}
EVIDENCE (sentence from the paper): {evidence}

Keep the question only if ALL hold:
1. A researcher would plausibly ask it (not trivia about formatting, figure numbers,
   trial counts or minor settings).
2. It is unambiguous across many papers: if it is about one specific paper's data,
   model or results, it names or clearly describes that paper.
3. The answer is supported by the evidence sentence.
Reply with JSON only: {{"keep": 0 or 1, "why": "<10 words>"}}"""


def cmd_judge(args):
    import requests
    url = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    models = (getattr(args, "models", None) or os.getenv("JUDGE_MODEL", "gemma4:26b")).split(",")
    rows = read_jsonl(CANDIDATES)
    pending = [r for r in rows if r["status"] == "pending"]
    print(f"judging {len(pending)} pending with {', '.join(models)} (kept only if all keep)")

    def one(r, model):
        resp = requests.post(f"{url}/api/chat", timeout=600, json={
            "model": model, "stream": False, "format": "json",
            "think": "low" if "gpt-oss" in model else False,
            "options": {"temperature": 0},
            "messages": [{"role": "user", "content": JUDGE_PROMPT.format(**r)}]})
        try:
            return json.loads(resp.json()["message"]["content"])
        except (json.JSONDecodeError, KeyError):
            return None

    from concurrent.futures import ThreadPoolExecutor
    verdicts = {id(r): [] for r in pending}
    for model in models:        # one model at a time: Ollama keeps one loaded on the GPU
        with ThreadPoolExecutor(6) as ex:
            for r, v in zip(pending, ex.map(lambda r: one(r, model), pending)):
                verdicts[id(r)].append((model, v))
    for r in pending:
        vs = verdicts[id(r)]
        if any(v is None for _, v in vs):
            continue            # stays pending; rerun judge to retry
        r["status"] = "kept" if all(v.get("keep") for _, v in vs) else "rejected"
        r["judge_why"] = "; ".join(f"{m}: {v.get('keep')} {v.get('why', '')}" for m, v in vs)
        print(f"  {r['status']:<8} {r['question'][:90]}  ({r['judge_why']})", flush=True)
    write_jsonl(CANDIDATES, rows)
    print(f"{sync_gold(rows)} in gold.jsonl. Spot-check: python -m eval.make_gold review --status kept")


# ── stats ────────────────────────────────────────────────────────────────────

def cmd_stats(args):
    rows = read_jsonl(CANDIDATES)
    from collections import Counter
    print("status:", dict(Counter(r["status"] for r in rows)))
    kept = [r for r in rows if r["status"] == "kept"]
    print("kept by type: ", dict(Counter(r["type"] for r in kept)))
    print("kept by paper:", dict(Counter(r["paper_id"] for r in kept)))
    print(f"gold.jsonl rows: {sync_gold(rows)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", help="separate gold file set, e.g. v2 (default: the original)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--max-total", type=int, default=80, help="stop at this many candidates")
    g.add_argument("--per-chunk", type=int, default=2)
    g.add_argument("--seed", type=int, default=0)
    g.add_argument("--workers", type=int, default=4)
    g.add_argument("--chroma-dir", help="index to draw chunks from (default data/chroma)")
    g.add_argument("--papers", help="only chunks of these arXiv ids (file, one per line)")
    rv = sub.add_parser("review")
    rv.add_argument("--status", default="pending", help="which rows to walk through (pending|kept)")
    j = sub.add_parser("judge")
    j.add_argument("--models", help="comma-separated judges; kept only if all keep")
    sub.add_parser("stats")
    args = ap.parse_args()
    use_set(args.set)
    {"generate": cmd_generate, "review": cmd_review, "judge": cmd_judge,
     "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    main()