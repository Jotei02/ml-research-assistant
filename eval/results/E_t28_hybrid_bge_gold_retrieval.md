# Retrieval: E_t28_hybrid_bge_gold

commit `no-commit` · index `data/chroma_t28`/`ml_papers` · 98 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.837 | 0.541 |
| semantic + reranker | 0.939 | 0.807 |
| semantic top-15 (reranker ceiling) | 0.878 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 5 | 1.000 | 0.379 |
| factual | 18 | 0.944 | 0.743 |
| method | 27 | 1.000 | 0.838 |
| reasoning | 37 | 0.946 | 0.914 |
| result | 11 | 0.727 | 0.667 |

## Misses (6): start here for the failure table

- `2603.06221_9#0` (_B. Subject heterogeneity and DN_): In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?  
  -> never retrieved (embedding stage)
- `2502.19167_20#0` (_B. Performance evaluation within PulseDB_ (part 1)): In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?  
  -> reached reranker, reranker dropped it
- `2502.19167_20#1` (_B. Performance evaluation within PulseDB_ (part 1)): Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?  
  -> never retrieved (embedding stage)
- `2112.12853_3#0` (**1. Introduction** (part 2)): In research estimating systolic blood pressure from ECG and PPG signals during surgery, what is the physiological relationship between pulse wave velocity and pulse arrival time?  
  -> never retrieved (embedding stage)
- `2011.02231_20#0` (TABLE IV (part 2)): In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?  
  -> never retrieved (embedding stage)
- `2011.02231_20#1` (TABLE IV (part 2)): For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?  
  -> never retrieved (embedding stage)
