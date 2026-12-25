# Retrieval: E_d28_hybrid_bge_tabq

commit `no-commit` · index `data/chroma_d28`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.700 | 0.328 |
| semantic + reranker | 0.900 | 0.525 |
| semantic top-15 (reranker ceiling) | 0.750 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.900 | 0.525 |

## Misses (2): start here for the failure table

- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
- `table#19` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?  
  -> never retrieved (embedding stage)
