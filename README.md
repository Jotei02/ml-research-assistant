# Local research assistant: a measured teardown

I built a research assistant that runs entirely on local models, then measured what every part is actually worth.

It answers questions about 50 physiological-signal papers (blood pressure, ECG, PPG, ballistocardiography) and cites
the paper and section. Each part was swapped or removed and re-scored on the same questions.

![Two questions: one answered from a paper with a citation, one the papers do not cover](docs/demo.gif)

*Recorded answers from the evaluation run, with the waiting time removed.*

## What I found

- **Better retrieval beat everything else.** Adding keyword search and a strong reranker raised correct answers from
  80% to 93% (+13 points, 95% interval +7 to +20) with the same answer model.
- **"Rerankers don't help" was wrong.** I had concluded that from one small reranker, which scored slightly worse than
  none. A stronger one was part of the largest gain in the project.
- **A 4B model did as well as a 27B one** once retrieval was good: 94% correct against 93%, on the original 28 papers.
- **A safety check was doing nothing useful.** It rewrote answers containing numbers it could not find in the source.
  Many of those numbers were correct, so it now only flags them.
- **The model often didn't say when its papers don't cover a question.** Of 17 off-topic questions sent to arXiv, 6 or 7 got
  no warning, depending on the judge. The code now adds that sentence itself.
- **Tables are still a weak spot.** Only 45% of questions about tables are answered correctly.
- **On questions its papers cover, it matched Claude Code with web search** (27 of 29 correct each). That sample is too
  small to rule out a gap of about 10 points either way. Claude Code was about twice as fast.

The reasoning, trade-offs and failure modes for each part are in the **[design teardown](docs/design.md)**. What was
decided and when, including what I got wrong, is in the **[decision log](docs/decisions.md)**.

## Results

| Setup | Papers | Right passage in top 5 | Correct answers | Off-topic answered from its papers |
| --- | --- | --- | --- | --- |
| Before: embedding search only | 28 | 73% | 80% | 8 of 25 |
| + keyword search and strong reranker | 28 | 89% | **93%** | 6 of 25 |
| Same, more papers | 50 | 88% | 93% | 8 of 25 |
| Same, 4B answer model | 28 | 89% | 94% | 6 of 25 |
| Same, on 104 unseen questions about the added papers | 50 | 86% | 92% | – |
| **Current default:** as above, but numbers are flagged, not rewritten | 50 | 88% | **94%** | 8 of 25 |

98 questions with known answers and 25 off-topic ones, unless noted. The last column counts off-topic questions the
assistant treated as covered by its papers (lower is better); 6 and 8 are not reliably different. Paired tests and intervals are in the [design teardown](docs/design.md).

## How it works

```mermaid
flowchart LR
    P[arXiv PDFs] --> K[chunks by section] --> I[(index)]
    Q[question] --> S[embedding search<br/>+ keyword search]
    I -.-> S
    S --> R[reranker] --> G{relevant<br/>enough?}
    G -- yes --> L[local LLM answers<br/>with citations]
    G -- no --> X[search arXiv] --> L
    L --> N[flag unverified numbers]
```

If no local paper covers a question, the assistant can fetch one from arXiv and add it. Set `AUTO_FETCH=0` to turn
that off.

## Quick try

Needs [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com). This uses the 4B model and the original 28
papers. Indexing downloads and parses the PDFs, which takes about 2–3 minutes per paper on a laptop.

```bash
uv venv .venv && VIRTUAL_ENV=.venv uv pip install -r requirements.txt && source .venv/bin/activate
ollama pull qwen3:4b && ollama pull qwen3-embedding
python seed.py --core
OLLAMA_MODEL=qwen3:4b python chat.py
```

Without a GPU the reranker adds about 13 seconds per question. `RERANKER_MODEL=none` turns it off, along with keyword
search, and gives the "Before" setup.

For the measured setup, pull `qwen3.6:27b`, run `python seed.py` for all 50 papers, then `python chat.py`.

## Settings

| Variable | Default | Options |
| --- | --- | --- |
| `OLLAMA_MODEL` | `qwen3.6:27b` | any Ollama model with tool calling |
| `RERANKER_MODEL` | `BAAI/bge-reranker-v2-m3` | another cross-encoder (set `LOCAL_MIN_SCORE` too), or `none` |
| `SEARCH` | `hybrid` | `dense` |
| `LOCAL_MIN_SCORE` | `0.6322` | relevance needed to answer from local papers |
| `NUMERIC_GUARD` | `note` | `rewrite`, `0` |
| `AUTO_FETCH` | `1` | `0` |

## Limitations

- An LLM wrote the questions and LLM judges scored the answers. No human checked these scores. Two different
  LLM judges did, and agreed on 387 of 392 answers; the second puts the main gain at 79% to 93%. They could still share a mistake.
- The relevance threshold was tuned on the same questions it is scored on. The 104 unseen questions are the check.
- Answers take about a minute on two T4 GPUs with the 27B model.
- One research field and 50 papers. I have not tested other domains or much larger collections.

## Reproduce

```bash
VIRTUAL_ENV=.venv uv pip install -r requirements-frozen.txt     # exact versions behind the results
ollama pull qwen3.6:27b && ollama pull qwen3-embedding && ollama pull gemma4:26b    # gemma4 is the judge
python seed.py
python -m pytest -q eval                                        # test_gating.py needs the index and Ollama
python -m eval.retrieval_eval --label my_run
python -m eval.answer_eval --label my_run
python -m eval.compare E_new_t50 my_run --answers               # needs both runs' JSON files
```

Reports for every run are in `eval/results/`; the raw JSON is not in the repo. The GPU runs used Kaggle's free tier
(`kaggle_runs/`). A PDF parser update can change the chunks slightly, so expect small differences.
Earlier results are in [docs/earlier-results.md](docs/earlier-results.md).
