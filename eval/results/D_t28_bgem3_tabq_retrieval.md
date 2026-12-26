# Retrieval: D_t28_bgem3_tabq

commit `no-commit` · index `data/chroma_t28_bgem3`/`ml_papers` · 20 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.500 | 0.178 |
| semantic + reranker | 0.500 | 0.181 |
| semantic top-15 (reranker ceiling) | 0.600 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| table | 20 | 0.500 | 0.181 |

## Misses (10): start here for the failure table

- `table#4` (table): In the benchmarking study of PPG-based cuffless blood pressure methods, what SBP/DBP MAE did the multimodal Inception model (PPG plus demographics) achieve in calibration-based testing?  
  -> never retrieved (embedding stage)
- `table#5` (table): In the benchmarking study of PPG-based cuffless blood pressure methods on NBPDB, how many subjects were in the calibration-free (CalFree) set?  
  -> never retrieved (embedding stage)
- `table#7` (table): In the calibration-free cuffless blood pressure study using ECG-PPG fusion on a Google Pixel Watch, how many of the HEART-Watch participants were male and how many female?  
  -> never retrieved (embedding stage)
- `table#8` (table): In the calibration-free cuffless blood pressure study using ECG-PPG fusion on a Google Pixel Watch, what was the participants' mean age?  
  -> never retrieved (embedding stage)
- `table#13` (table): In the RPnet study on R-peak detection in noisy ECG, what F1-score did the model achieve on the NSTDB dataset?  
  -> never retrieved (embedding stage)
- `table#14` (table): In the RPnet study on R-peak detection in noisy ECG, what recall did the model achieve on MIT-BIH?  
  -> never retrieved (embedding stage)
- `table#16` (table): In the BP-Net study on continuous arterial blood pressure estimation, what was the mean diastolic blood pressure in the dataset?  
  -> reached reranker, reranker dropped it
- `table#17` (table): In the PPGnet study on device-independent heart rate estimation, what hidden size and how many layers did the first LSTM use?  
  -> never retrieved (embedding stage)
- `table#18` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?  
  -> never retrieved (embedding stage)
- `table#19` (table): In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?  
  -> reached reranker, reranker dropped it
