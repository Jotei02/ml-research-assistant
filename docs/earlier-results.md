# Earlier results (before December 23, 2026)

First round of measurements: 28 papers, dense search only, no intervals. Kept as history. Two of its conclusions were later overturned:

- "The reranker hurts" was true of one small model. A stronger one is the largest gain in the project.
- "The answer model is the bottleneck" was wrong. Better retrieval raised correct answers from 80% to 93% with the same model.

Current results: [README](../README.md) and [design.md](design.md).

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
