# Retrieval: D_t50_bgem3_gold

commit `no-commit` · index `data/chroma_t50_bgem3`/`ml_papers` · 98 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.724 | 0.463 |
| semantic + reranker | 0.724 | 0.463 |
| semantic top-15 (reranker ceiling) | 0.745 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 5 | 0.600 | 0.500 |
| factual | 18 | 0.722 | 0.349 |
| method | 27 | 0.741 | 0.518 |
| reasoning | 37 | 0.757 | 0.465 |
| result | 11 | 0.636 | 0.498 |

## Misses (27): start here for the failure table

- `2112.12853_12#0` (_2.5. Feature selection and regression model_ (part 2)): In the systolic blood pressure estimation study using ECG and PPG during surgery, what fallback strategy is employed when no features from any category demonstrate a strong correlation with SBP?  
  -> never retrieved (embedding stage)
- `2608.26325_45#1` (**4 DISCUSSION** (part 3)): What do the mixed performance results of the wrist-worn cuffless blood pressure model imply about its ability to replace traditional cuff-based measurements in clinical settings?  
  -> reached reranker, reranker dropped it
- `2502.19167_33#0` (VI. SUMMARY): What factor was identified as a primary contributor to dataset drifts in blood pressure prediction models, and what technique was explored to mitigate this issue?  
  -> never retrieved (embedding stage)
- `1706.03373_3#0` (I. INTRODUCTION (part 3)): In systems that use ballistocardiograms for heart rate monitoring, why is there a temporal discrepancy between the electrical signals from an ECG and the mechanical signals from the BCG?  
  -> never retrieved (embedding stage)
- `2603.06221_9#0` (_B. Subject heterogeneity and DN_): In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?  
  -> never retrieved (embedding stage)
- `2603.06221_9#1` (_B. Subject heterogeneity and DN_): Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?  
  -> never retrieved (embedding stage)
- `2512.22926_11#0` (B. Evaluation Metrics): In the hybrid heartbeat detection study for ballistocardiogram signals, how is the precision metric calculated regarding the tolerance for timing errors?  
  -> reached reranker, reranker dropped it
- `1808.04804_27#0` (3 Algorithm results (part 1)): In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?  
  -> never retrieved (embedding stage)
- `2112.12853_15#0` (_2.6. Performance comparisons with other methods_): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what clinical baseline was used to represent the standard practice of relying on the most recent intermittent measurement?  
  -> never retrieved (embedding stage)
- `2601.00081_60#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 6)): Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?  
  -> never retrieved (embedding stage)
- `2602.04725_6#1` (1 INTRODUCTION (part 4)): For the study that benchmarks neural architectures for PPG-based blood pressure estimation, which specific demographic variables were incorporated into the models to assess their impact on accuracy and generalization?  
  -> never retrieved (embedding stage)
- `2606.07692_14#0` (**4.1 Self-supervised pretraining** (part 2)): In the BCG-FM foundation model for cardiac health sensing, how were positive training pairs constructed to ensure they shared physiological context while varying in nightly conditions?  
  -> never retrieved (embedding stage)
- `2606.07692_14#1` (**4.1 Self-supervised pretraining** (part 2)): What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?  
  -> never retrieved (embedding stage)
- `2502.19167_20#0` (_B. Performance evaluation within PulseDB_ (part 1)): In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?  
  -> never retrieved (embedding stage)
- `2502.19167_20#1` (_B. Performance evaluation within PulseDB_ (part 1)): Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?  
  -> never retrieved (embedding stage)
- `2112.12853_3#0` (**1. Introduction** (part 2)): In research estimating systolic blood pressure from ECG and PPG signals during surgery, what is the physiological relationship between pulse wave velocity and pulse arrival time?  
  -> never retrieved (embedding stage)
- `2112.12853_3#1` (**1. Introduction** (part 2)): Beyond pulse arrival time, which specific characteristics derived from photoplethysmography signals have been explored for their correlation with blood pressure?  
  -> never retrieved (embedding stage)
- `2608.26325_46#0` (**4 DISCUSSION** (part 4)): In the calibration-free blood pressure estimation study using Google Pixel Watch data, how did the model's accuracy for diastolic blood pressure differ between participants with obesity and those without?  
  -> never retrieved (embedding stage)
- `2112.12853_25#1` (**4. Discussion** (part 6)): For the study on non-invasive blood pressure monitoring in surgical patients, how many individuals were removed from the dataset due to issues like poor signal quality or cardiac arrhythmia?  
  -> never retrieved (embedding stage)
- `2603.06221_2#0` (I. INTRODUCTION (part 2)): In the research comparing query-based and dense prediction methods for pillow-based ballistocardiography, how many held-out subjects were used to evaluate the different model configurations?  
  -> never retrieved (embedding stage)
- `2603.06221_2#1` (I. INTRODUCTION (part 2)): What is the primary scientific contribution of the study that investigates point-set versus dense output for J-peak detection in ballistocardiography?  
  -> never retrieved (embedding stage)
- `2112.12853_14#0` (_2.5. Feature selection and regression model_ (part 4)): In the study estimating systolic blood pressure from ECG and PPG during surgery, how many recent intermittent measurements were incorporated into the multiple linear regression model?  
  -> never retrieved (embedding stage)
- `2112.12853_14#1` (_2.5. Feature selection and regression model_ (part 4)): Why did the researchers in the systolic blood pressure estimation study choose to limit the regression model to the most recent 9 intermittent measurements rather than using more?  
  -> never retrieved (embedding stage)
- `2011.02231_20#0` (TABLE IV (part 2)): In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?  
  -> never retrieved (embedding stage)
- `2011.02231_20#1` (TABLE IV (part 2)): For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?  
  -> never retrieved (embedding stage)
- `1808.04804_14#0` (2.2.2 QRS primary boundaries): In the wavelet-based ECG analysis method described, what specific verification step is taken to prevent errors when delineating QRS complexes with complex morphologies, such as an M-shape?  
  -> never retrieved (embedding stage)
- `2204.08989_5#1` (II. RELATED WORKS (part 2)): For the convolutional neural network approach described in reference [10], what specific pre-processing techniques are applied to the RGB channel signals before they enter the network?  
  -> never retrieved (embedding stage)
