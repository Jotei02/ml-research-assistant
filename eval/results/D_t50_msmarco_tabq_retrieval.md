# Retrieval: D_t50_msmarco_tabq

commit `no-commit` · index `data/chroma_t50`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.400 | 0.105 |
| semantic + reranker | 0.400 | 0.091 |
| semantic top-15 (reranker ceiling) | 0.450 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.400 | 0.091 |

## Misses (12): start here for the failure table

- `table#4` (table): In the benchmarking study of PPG-based cuffless blood pressure methods, what SBP/DBP MAE did the multimodal Inception model (PPG plus demographics) achieve in calibration-based testing?  
  -> reached reranker, reranker dropped it
- `table#5` (table): In the benchmarking study of PPG-based cuffless blood pressure methods on NBPDB, how many subjects were in the calibration-free (CalFree) set?  
  -> never retrieved (embedding stage)
- `table#8` (table): In the calibration-free cuffless blood pressure study using ECG-PPG fusion on a Google Pixel Watch, what was the participants' mean age?  
  -> never retrieved (embedding stage)
- `table#9` (table): In the BCG foundation model study for ambient cardiac sensing, which downstream head predicted age best across all ages, and with what MAE?  
  -> never retrieved (embedding stage)
- `table#10` (table): In the BCG foundation model study for ambient cardiac sensing, what age-prediction MAE did the linear Ridge probe achieve across all ages?  
  -> never retrieved (embedding stage)
- `table#13` (table): In the RPnet study on R-peak detection in noisy ECG, what F1-score did the model achieve on the NSTDB dataset?  
  -> never retrieved (embedding stage)
- `table#14` (table): In the RPnet study on R-peak detection in noisy ECG, what recall did the model achieve on MIT-BIH?  
  -> never retrieved (embedding stage)
- `table#15` (table): In the BP-Net study on continuous arterial blood pressure estimation, what range and mean of systolic blood pressure did the dataset cover?  
  -> never retrieved (embedding stage)
- `table#16` (table): In the BP-Net study on continuous arterial blood pressure estimation, what was the mean diastolic blood pressure in the dataset?  
  -> never retrieved (embedding stage)
- `table#17` (table): In the PPGnet study on device-independent heart rate estimation, what hidden size and how many layers did the first LSTM use?  
  -> never retrieved (embedding stage)
- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
- `table#19` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?  
  -> never retrieved (embedding stage)
