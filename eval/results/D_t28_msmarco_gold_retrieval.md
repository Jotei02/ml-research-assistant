# Retrieval: D_t28_msmarco_gold

commit `no-commit` · index `data/chroma_t28`/`ml_papers` · 98 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.837 | 0.541 |
| semantic + reranker | 0.796 | 0.535 |
| semantic top-15 (reranker ceiling) | 0.878 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 5 | 0.800 | 0.392 |
| factual | 18 | 0.722 | 0.412 |
| method | 27 | 0.852 | 0.600 |
| reasoning | 37 | 0.838 | 0.589 |
| result | 11 | 0.636 | 0.462 |

## Misses (20): start here for the failure table

- `2608.26325_32#0` (_2.9.4 Subgroup Study_): In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?  
  -> never retrieved (embedding stage)
- `2608.26325_45#0` (**4 DISCUSSION** (part 3)): In the research on cuffless blood pressure estimation using multimodal ECG and PPG fusion on a smartwatch, how did the proposed model perform against the IEEE 1708 and BHS grading standards compared to AAMI requirements?  
  -> reached reranker, reranker dropped it
- `1706.03373_3#0` (I. INTRODUCTION (part 3)): In systems that use ballistocardiograms for heart rate monitoring, why is there a temporal discrepancy between the electrical signals from an ECG and the mechanical signals from the BCG?  
  -> reached reranker, reranker dropped it
- `2603.06221_9#0` (_B. Subject heterogeneity and DN_): In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?  
  -> never retrieved (embedding stage)
- `2112.12853_15#0` (_2.6. Performance comparisons with other methods_): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what clinical baseline was used to represent the standard practice of relying on the most recent intermittent measurement?  
  -> reached reranker, reranker dropped it
- `2601.00081_60#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 6)): Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?  
  -> never retrieved (embedding stage)
- `2606.07692_14#0` (**4.1 Self-supervised pretraining** (part 2)): In the BCG-FM foundation model for cardiac health sensing, how were positive training pairs constructed to ensure they shared physiological context while varying in nightly conditions?  
  -> never retrieved (embedding stage)
- `2502.19167_20#1` (_B. Performance evaluation within PulseDB_ (part 1)): Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?  
  -> never retrieved (embedding stage)
- `2112.12853_3#0` (**1. Introduction** (part 2)): In research estimating systolic blood pressure from ECG and PPG signals during surgery, what is the physiological relationship between pulse wave velocity and pulse arrival time?  
  -> never retrieved (embedding stage)
- `2112.12853_3#1` (**1. Introduction** (part 2)): Beyond pulse arrival time, which specific characteristics derived from photoplethysmography signals have been explored for their correlation with blood pressure?  
  -> reached reranker, reranker dropped it
- `2608.26325_46#0` (**4 DISCUSSION** (part 4)): In the calibration-free blood pressure estimation study using Google Pixel Watch data, how did the model's accuracy for diastolic blood pressure differ between participants with obesity and those without?  
  -> reached reranker, reranker dropped it
- `2608.26325_27#0` (_2.8.2 Data Preparation_): In the calibration-free blood pressure estimation study using Google Pixel Watch data, what specific encoding technique was applied to categorical demographic variables like sex and race, and what was the rationale behind this choice?  
  -> never retrieved (embedding stage)
- `2606.07692_12#0` (**3.3 Labels and downstream targets** (part 2)): In the BCG-FM foundation model for cardiac sensing, what specific hyperparameters were configured for the hidden layer and dropout rate, and which dimensionality was used for the downstream feature projection?  
  -> never retrieved (embedding stage)
- `2606.07692_12#1` (**3.3 Labels and downstream targets** (part 2)): How does the BCG-FM framework generate the target view for its self-supervised learning process?  
  -> never retrieved (embedding stage)
- `2112.12853_25#0` (**4. Discussion** (part 6)): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what was the rationale for simulating intermittent measurements using continuous data rather than relying on direct cuff-based readings?  
  -> reached reranker, reranker dropped it
- `2112.12853_25#1` (**4. Discussion** (part 6)): For the study on non-invasive blood pressure monitoring in surgical patients, how many individuals were removed from the dataset due to issues like poor signal quality or cardiac arrhythmia?  
  -> reached reranker, reranker dropped it
- `2112.12853_14#0` (_2.5. Feature selection and regression model_ (part 4)): In the study estimating systolic blood pressure from ECG and PPG during surgery, how many recent intermittent measurements were incorporated into the multiple linear regression model?  
  -> never retrieved (embedding stage)
- `2011.02231_20#0` (TABLE IV (part 2)): In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?  
  -> never retrieved (embedding stage)
- `2011.02231_20#1` (TABLE IV (part 2)): For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?  
  -> never retrieved (embedding stage)
- `1808.04804_14#0` (2.2.2 QRS primary boundaries): In the wavelet-based ECG analysis method described, what specific verification step is taken to prevent errors when delineating QRS complexes with complex morphologies, such as an M-shape?  
  -> reached reranker, reranker dropped it
