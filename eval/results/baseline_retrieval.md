# Retrieval: baseline

commit `no-commit+dirty` · index `data/chroma`/`ml_papers` · 12 questions

| Variant | Hit@5 | MRR@5 |
| --- | --- | --- |
| semantic only | 1.000 | 0.694 |
| semantic + reranker | 1.000 | 0.764 |
| semantic top-15 (reranker ceiling) | 1.000 | - |

By question type (reranked):

| Type | n | Hit@5 | MRR@5 |
| --- | --- | --- | --- |
| definition | 2 | 1.000 | 0.333 |
| factual | 6 | 1.000 | 0.833 |
| reasoning | 3 | 1.000 | 0.833 |
| result | 1 | 1.000 | 1.000 |

## Misses (0): start here for the failure table

