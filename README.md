# ML Research Paper Assistant

An agentic RAG assistant over 28 physiological-signal papers (BCG, ECG, PPG, cuffless blood pressure,
PTT/PAT). It answers from the local papers and cites **paper (arXiv ID) and section**. When the
local papers don't cover a question, it searches arXiv. Everything runs locally on Ollama.

## TL;DR

A measured study of what actually improves a local RAG system, built on a working assistant. Every change below
was evaluated on fixed question sets: 98 in-corpus and 25 out-of-scope (end-to-end comparisons use a 36–40 question subset).

- **The embedder mattered most, and the reranker hurt.** Moving from MiniLM to qwen3-embedding raised Hit@5 from
  0.49 to 0.71. A cross-encoder reranker helped the weak embedder but cut the strong one's Hit@5 by 0.08, so it is off by default.
- **Relevance is not answerability.** A reranker score measures topical match and let 85% of near-miss questions
  through. Gating on the embedder's cosine similarity more than doubled how often off-topic questions are declined
  (0.24 → 0.56) and halved latency (61 s → 30 s), with no loss of accuracy.
- **Overall (default config, 98 questions):** 80% judged correct, and 96% of answers cite the right paper.
  Differences of about ±2 questions are noise, measured by re-running the same config.

## Results

All numbers are on the same 781 chunks. Only the component named in each row changes.
Gold set: 98 auto-generated, judge-filtered questions over 25 of the 28 papers (`eval/gold.jsonl`).
Out-of-scope set: 25 questions, of which 13 are near misses and 12 unrelated (`eval/oos_questions.jsonl`).

### 1. Retrieval (98 questions)

| Embedder | Reranker | Hit@5 | MRR@5 | Hit@15 (ceiling) |
|---|---|---|---|---|
| all-MiniLM-L6-v2 (baseline) | none | 0.490 | 0.371 | 0.673 |
| all-MiniLM-L6-v2 (baseline) | ms-marco-MiniLM-L-6 | 0.561 | 0.440 | 0.673 |
| **qwen3-embedding (Ollama)** | **none** | **0.714** | **0.517** | **0.857** |
| qwen3-embedding (Ollama) | ms-marco-MiniLM-L-6 | 0.633 | 0.475 | 0.857 |

**Finding 1.** Swapping the embedder is the largest single gain (Hit@5 +0.22). The small cross-encoder
helps a weak embedder and **hurts** a strong one (−0.08 Hit@5). It is now the bottleneck, so it is turned off
by default.

### 2. Routing: when should it answer from the local papers? (98 in-corpus vs 25 out-of-scope)

| Gate | In-corpus kept | Out-of-scope blocked | Near misses blocked |
|---|---|---|---|
| Cross-encoder score ≥ −2.8 (baseline) | 0.98 | 0.44 | 0.15 |
| **qwen3-embedding cosine ≥ 0.66** | **0.96** | **0.68** | — |
| LLM "are these excerpts answerable?" (qwen3.6:27b, top-5) | 0.55 | 0.68 | 0.54 |

**Finding 2.** A cross-encoder relevance score measures topical match, not answerability. It lets
85% of near-miss questions through ("glucose from PPG", "EEG seizure detection"). Thresholding the stronger
embedder's similarity blocks more off-topic questions at almost no recall cost. The LLM gate blocks near
misses best but also rejects 45% of answerable questions. Most of those are cases where retrieval missed the evidence,
so it is not used.

### 3. End to end (`ask()`, judged by gemma4:26b; 36–40 in-corpus + 25 out-of-scope)

| Config | Correct | Cites gold paper | Out-of-scope declined | Near misses declined | Median latency |
|---|---|---|---|---|---|
| Baseline: MiniLM + ms-marco reranker, gate −2.8 | 0.750 | 0.944 | 0.24 | 0.08 | 61 s |
| qwen3-embedding, no reranker, gate 0.66, top-5 | 0.694 | 0.944 | **0.52** | **0.46** | **33 s** |
| **qwen3-embedding, no reranker, gate 0.66, top-8 (default)** | **0.750** | **0.950** | **0.56** | **0.54** | **30 s** |
| + answer model qwen3.8:27b (not adopted) | 0.775 | 0.975 | 0.44 | 0.23 | 44 s |
| + "give specific values" prompt rule (reverted) | 0.800 | 0.950 | 0.32 | 0.23 | 29 s |
| **Default, full set: 98 in-corpus + 25 out-of-scope** | **0.796** | **0.959** | 0.48 | 0.46 | 44 s (6 workers) |

Re-running the same default config gave 0.48 vs 0.56 declined on the same 25 out-of-scope questions, even at temperature 0, so treat differences of about ±2 questions as noise.

**Finding 3.** Better retrieval did not raise in-corpus correctness, which is already limited by the answer model.
On 36 paired questions the top-5 config scored 3 better and 5 worse than the baseline, and top-8 scored 4 better and
5 worse (26 vs 27 correct). Both differences are within noise (±0.07). What the new config does change is that it
**more than doubles how often off-topic questions are declined** (0.24 → 0.56; near misses 0.08 → 0.54) and **halves latency**. The remaining errors are mostly missed specific details (a BMI cut-off, a time tolerance),
not wrong papers: citation accuracy is 94% in both configs.

**Finding 4.** Accuracy and abstention trade off. A more willing answerer (qwen3.8, or a prompt rule asking for
specific values) gains +1 to +2 correct out of 40 but declines far fewer off-topic questions (0.56 → 0.32–0.44). Both were rejected.
Failure analysis of the default's 10 wrong answers: 6 retrieval misses, 4 generation misses
(`eval/results/qwen3emb_top8_failures.md`).

The judge is a different model family (gemma4) from the answerer (qwen3.6:27b). "cited" means the gold
paper's arXiv ID is among the cited sources. Crashed runs (a thread race in the eval harness, now fixed) are
excluded and counted.

## Quickstart

```bash
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -r requirements.txt
ollama pull qwen3.6:27b && ollama pull qwen3-embedding   # answer model + embedder
python seed.py                       # downloads + indexes data/seed_papers.txt into data/chroma (qwen3-embedding)
python -c "from agent.agent import ask; print(ask('how is pulse transit time used to estimate blood pressure?'))"
```

Defaults are the best measured config: qwen3-embedding, no local reranker, cosine gate 0.66.
Baseline config: `EMBED_BACKEND=st RERANKER_MODEL=cross-encoder/ms-marco-MiniLM-L-6-v2 CHROMA_DIR=data/chroma_minilm`.

Config is all env vars: `OLLAMA_MODEL` (default qwen3.6:27b), `EMBED_BACKEND` (st|ollama),
`EMBED_MODEL`, `CHROMA_DIR`, `RERANKER_MODEL` (HF id or `none`), `LOCAL_MIN_SCORE`, `GATE` (score|llm).

## Chat (follow-up questions)

```bash
python chat.py
You> how is pulse transit time used to estimate blood pressure?
Assistant> ... [1] ... [5]
  [1] Calibration-Free Cuffless Blood Pressure Estimation ... (arXiv:2608.26325) — 2.4.4 Pulse Wave Velocity
You> which of those papers used a smartwatch?
(searched: Which of the papers cited ... utilized a smartwatch?)
Assistant> ... Google Pixel Watch (arXiv:2608.26325) ...
```
Commands: `/sources`, `/reset`, `/quit`. A follow-up is first rewritten into a standalone search question
(`agent.agent._condense`), because local retrieval runs before the agent sees the conversation. The last 3 turns are
passed to the agent as chat history. In code, use `ask(question, history=[(user, answer), ...])`.

Follow-up test (`python -m eval.followup_eval`, 5 elliptical follow-ups such as "how did they decide when to stop
pretraining it?"): the gold paper is cited **5/5 with memory vs 3/5 without**. That's a small sample, but every
rewritten query named the right paper or method.

## Full setup (data, indexes, eval)

The paper PDFs (`data/papers/`) and the Chroma indexes (`data/chroma*/`) are not in the repo. `python seed.py`
downloads the 28 papers listed in `data/seed_papers.txt` from arXiv and builds the qwen3-embedding index.

```bash
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -r requirements-frozen.txt   # exact versions used for the results
#   if the GPU driver is older than CUDA 13: install a matching torch build, e.g.
#   VIRTUAL_ENV=.venv uv pip install torch --index-url https://download.pytorch.org/whl/cu124
ollama pull qwen3.6:27b && ollama pull qwen3-embedding    # answer model + embedder
ollama pull gemma4:26b                                     # judge, only for eval/
python seed.py && python seed.py --list                    # build the index; expect 28 papers
EMBED_BACKEND=st python -m eval.reembed --src data/chroma --dst data/chroma_minilm   # baseline index (optional)
python -m pytest -q eval/test_metrics.py eval/test_gating.py
```
The index must be queried with **the same embedding model** it was built with (qwen3-embedding, 4096-dim).
A rebuilt index may chunk slightly differently if the PDF parser version changes, so exact numbers can drift.

## Reproduce the tables

```bash
python -m eval.make_gold generate --max-total 110 && python -m eval.make_gold judge   # gold set
python -m eval.retrieval_eval --label X [--chroma-dir DIR]       # table 1
python -m eval.routing_eval  --label X [--chroma-dir DIR]        # table 2 (threshold sweep)
python -m eval.gate_eval     --label X                           # table 2 (LLM gate)
python -m eval.answer_eval   --label X --limit 40                # table 3
```
Results land in `eval/results/`. Files named `baseline_*` (no number) are the Nov-22 **3-paper pilot**, kept as history. The real baseline is `baseline28_*`.

## Architecture

```mermaid
flowchart LR
    subgraph Index["Indexing (seed.py → ingestion/)"]
        A[arXiv PDFs] --> B[pymupdf4llm parse] --> C[section-aware chunks] --> D[qwen3-embedding] --> E[(ChromaDB)]
    end
    subgraph Answer["Answering (agent/)"]
        Q[question + chat history] --> R[condense follow-up into<br/>a standalone query]
        R --> S[top-15 semantic search]
        E -.-> S
        S --> T[optional cross-encoder<br/>off by default]
        T --> U[max 2 chunks per section]
        U --> G{cosine gate<br/>≥ 0.66?}
        G -- yes --> L[LLM answers from local<br/>excerpts with citations]
        G -- no --> X[agent tools:<br/>search_arxiv, add_paper_to_db]
        X --> L
        L --> N[numeric grounding guard] --> O[answer + paper/section citations]
    end
```

`seed.py` builds the index. `retrieval/retriever.py` runs the search and the gate. `agent/` is a LangChain
tool-calling agent with three tools: `search_local_papers`, `search_arxiv` and `add_paper_to_db`. Local search always
runs first. The numeric grounding guard rewrites any answer that contains numbers not found in the tool output.

## Limitations

- The gold set is LLM-generated (qwen3.6:27b) and LLM-filtered (gemma4:26b), not fully hand-reviewed.
  End-to-end correctness is LLM-judged. 3 of 28 papers have no gold questions.
- Retrieval gains did not translate into answer accuracy (26 vs 27 of 36 paired); the answer model is now the bottleneck.
- Some "out-of-scope" questions are probably answerable from the corpus ("BP from BCG", "PEP and BCG",
  "attention in BCG"). Blocking rates are therefore slight underestimates of gate quality.
- Not done: a stronger reranker (bge-reranker-v2-m3 took 13 s/query on CPU because the CUDA torch build could not be
  installed in time), 200- vs 512-token chunking, LLM comparison (gemma4 / medgemma), hand-written
  cross-paper questions, FastAPI endpoints. Chat memory is kept per process (not persisted).
- Latency is about 30 s per question (median) with a 27B model, which is too slow for interactive use.
