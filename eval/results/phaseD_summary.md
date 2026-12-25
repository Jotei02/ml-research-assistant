# Phase D: retrieval matrix (Kaggle 2×T4, 2026-12-23)

Hit@5 unless noted. Paired tests: `python -m eval.compare …` (significant = bootstrap 95% CI excludes 0 AND exact McNemar p < 0.05).
Gold sets: **gold** = original 98 questions (28 papers); **v2** = 104 new questions on the 22 added papers (two-judge filtered, 125 candidates → 104 kept); **tabq** = 20 table questions.
Indexes are nested: the 28-paper index is a subset of the 50-paper one (identical chunks and embeddings).

| Config (table-aware chunks) | gold @28 | gold @50 | v2 @50 | tabq @28 |
| --- | --- | --- | --- | --- |
| dense (old default) | 0.735 | 0.735 | 0.702 | 0.20 |
| hybrid BM25 + dense (RRF) | 0.806 | 0.776 | 0.721 | 0.35 |
| + ms-marco MiniLM reranker | 0.684 | 0.653 | 0.606 | 0.10 |
| + bge-reranker-v2-m3 | 0.827* | 0.765 | 0.817* | 0.40 |
| **hybrid + bge-reranker-v2-m3** | **0.888*** | **0.878** | **0.856*** | 0.60 |
| bge-m3 embedder instead of qwen3-embedding | 0.643 | 0.612 | 0.615 | 0.30 |
| section cap off | 0.735 | 0.735 | 0.702 | 0.20 |

\* vs dense on the same set: hybrid+bge @28 +0.153 [+0.061, +0.245], 19 wins / 4 losses, p = 0.003; on v2 +0.154 [+0.067, +0.240], 20/4, p = 0.002. bge alone: p = 0.035 / 0.012.

Findings
- **The reranker verdict flips with reranker quality.** The weak ms-marco cross-encoder hurts at every size (−0.05 to −0.10); a strong one (bge-reranker-v2-m3) is the biggest single gain. "Rerankers don't help" was a statement about one small model.
- **Hybrid alone is not significant** (+0.07, p = 0.17), but hybrid + strong reranker is the best config everywhere: BM25 brings exact-term candidates (numbers, acronyms) that the reranker can then place.
- **Scale 28 → 50 papers** (more distractors): dense unchanged (0.735 → 0.735); hybrid+bge 0.888 → 0.878 (1 question). Retrieval is robust at 2× corpus size.
- **Table-only chunks hurt table questions** (Phase B): 0.60 → 0.20 with dense, p = 0.02. Hybrid+bge recovers them to 0.60. Chunking (table-aware vs control vs tables-twice) makes no significant difference on the main gold set.
- **Section cap** (max 2 chunks per section) never changed a top-5 result: removable.
- **bge-m3 embeddings** are worse than qwen3-embedding (−0.09, p = 0.08).
- **Gate drift**: best score threshold is the same at 28 and 50 papers (0.65, F1 0.946 → 0.941; one extra out-of-corpus question answered).
