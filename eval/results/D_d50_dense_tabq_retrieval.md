# Retrieval: D_d50_dense_tabq

commit `no-commit` · index `data/chroma_d50`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.700 | 0.324 |
| semantic + reranker | 0.700 | 0.324 |
| semantic top-15 (reranker ceiling) | 0.750 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.700 | 0.324 |

## Misses (6): start here for the failure table

- `table#9` (table): In the BCG foundation model study for ambient cardiac sensing, which downstream head predicted age best across all ages, and with what MAE?  
  -> reached reranker, reranker dropped it
- `table#10` (table): In the BCG foundation model study for ambient cardiac sensing, what age-prediction MAE did the linear Ridge probe achieve across all ages?  
  -> never retrieved (embedding stage)
- `table#13` (table): In the RPnet study on R-peak detection in noisy ECG, what F1-score did the model achieve on the NSTDB dataset?  
  -> never retrieved (embedding stage)
- `table#14` (table): In the RPnet study on R-peak detection in noisy ECG, what recall did the model achieve on MIT-BIH?  
  -> never retrieved (embedding stage)
- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
- `table#19` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?  
  -> never retrieved (embedding stage)
