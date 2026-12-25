# Retrieval: E_t28_hybrid_bge_tabq

commit `no-commit` · index `data/chroma_t28`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.500 | 0.116 |
| semantic + reranker | 0.750 | 0.286 |
| semantic top-15 (reranker ceiling) | 0.500 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.750 | 0.286 |

## Misses (5): start here for the failure table

- `table#8` (table): In the calibration-free cuffless blood pressure study using ECG-PPG fusion on a Google Pixel Watch, what was the participants' mean age?  
  -> never retrieved (embedding stage)
- `table#14` (table): In the RPnet study on R-peak detection in noisy ECG, what recall did the model achieve on MIT-BIH?  
  -> never retrieved (embedding stage)
- `table#16` (table): In the BP-Net study on continuous arterial blood pressure estimation, what was the mean diastolic blood pressure in the dataset?  
  -> never retrieved (embedding stage)
- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
- `table#19` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?  
  -> never retrieved (embedding stage)
