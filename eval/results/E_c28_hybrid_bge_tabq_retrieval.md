# Retrieval: E_c28_hybrid_bge_tabq

commit `no-commit` · index `data/chroma_c28`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.700 | 0.317 |
| semantic + reranker | 0.950 | 0.540 |
| semantic top-15 (reranker ceiling) | 0.750 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.950 | 0.540 |

## Misses (1): start here for the failure table

- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
