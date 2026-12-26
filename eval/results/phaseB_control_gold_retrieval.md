# Retrieval: phaseB_control_gold

commit `no-commit` · index `data/chroma_control`/`ml_papers` · 98 questions

| Variant | Hit@5 | MRR@5 |
| --- | --- | --- |
| semantic only | 0.714 | 0.518 |
| semantic + reranker | 0.714 | 0.518 |
| semantic top-15 (reranker ceiling) | 0.867 | - |

By question type (reranked):

| Type | n | Hit@5 | MRR@5 |
| --- | --- | --- | --- |
| definition | 5 | 0.600 | 0.267 |
| factual | 18 | 0.667 | 0.465 |
| method | 27 | 0.778 | 0.488 |
| reasoning | 37 | 0.703 | 0.577 |
| result | 11 | 0.727 | 0.598 |

## Misses (28): start here for the failure table

- `2112.12853_12#0` (_2.5. Feature selection and regression model_ (part 2)): In the systolic blood pressure estimation study using ECG and PPG during surgery, what fallback strategy is employed when no features from any category demonstrate a strong correlation with SBP?  
  -> reached reranker, reranker dropped it
- `2608.26325_32#0` (_2.9.4 Subgroup Study_): In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?  
  -> never retrieved (embedding stage)
- `1706.03373_3#0` (I. INTRODUCTION (part 3)): In systems that use ballistocardiograms for heart rate monitoring, why is there a temporal discrepancy between the electrical signals from an ECG and the mechanical signals from the BCG?  
  -> reached reranker, reranker dropped it
- `2603.06221_9#0` (_B. Subject heterogeneity and DN_): In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?  
  -> never retrieved (embedding stage)
- `2603.06221_9#1` (_B. Subject heterogeneity and DN_): Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?  
  -> reached reranker, reranker dropped it
- `2601.00081_55#0` (**Limitations and future direc-** > **9.4 Machine learning** (part 1)): In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?  
  -> reached reranker, reranker dropped it
- `1808.04804_27#0` (3 Algorithm results (part 1)): In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?  
  -> reached reranker, reranker dropped it
- `2112.12853_15#0` (_2.6. Performance comparisons with other methods_): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what clinical baseline was used to represent the standard practice of relying on the most recent intermittent measurement?  
  -> reached reranker, reranker dropped it
- `2601.00081_60#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 6)): Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?  
  -> never retrieved (embedding stage)
- `1808.04804_8#0` (1 Wavelet transform (part 3)): In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?  
  -> never retrieved (embedding stage)
- `2606.07692_14#0` (**4.1 Self-supervised pretraining** (part 2)): In the BCG-FM foundation model for cardiac health sensing, how were positive training pairs constructed to ensure they shared physiological context while varying in nightly conditions?  
  -> never retrieved (embedding stage)
- `2502.19167_20#0` (_B. Performance evaluation within PulseDB_ (part 1)): In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?  
  -> reached reranker, reranker dropped it
- `2502.19167_20#1` (_B. Performance evaluation within PulseDB_ (part 1)): Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?  
  -> never retrieved (embedding stage)
- `2601.00081_56#0` (**Limitations and future direc-** > **9.4 Machine learning** (part 2)): In the cuffless blood pressure monitoring study using physics-informed neural networks, why did the researchers choose to apply electrodes directly to unprepared skin rather than using saline solution to improve contact impedance?  
  -> reached reranker, reranker dropped it
- `2601.00081_56#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 2)): For the dataset involving interventions like the cold pressor test and Valsalva maneuver, what was the rationale behind including these dynamic segments in both the training and test sets instead of isolating them?  
  -> reached reranker, reranker dropped it
- `2112.12853_3#0` (**1. Introduction** (part 2)): In research estimating systolic blood pressure from ECG and PPG signals during surgery, what is the physiological relationship between pulse wave velocity and pulse arrival time?  
  -> never retrieved (embedding stage)
- `2606.07692_11#1` (**3.3 Labels and downstream targets** (part 1)): What are the five primary task families used to evaluate the performance of the BCG-FM foundation model?  
  -> reached reranker, reranker dropped it
- `2608.26325_27#0` (_2.8.2 Data Preparation_): In the calibration-free blood pressure estimation study using Google Pixel Watch data, what specific encoding technique was applied to categorical demographic variables like sex and race, and what was the rationale behind this choice?  
  -> never retrieved (embedding stage)
- `2606.07692_12#0` (**3.3 Labels and downstream targets** (part 2)): In the BCG-FM foundation model for cardiac sensing, what specific hyperparameters were configured for the hidden layer and dropout rate, and which dimensionality was used for the downstream feature projection?  
  -> never retrieved (embedding stage)
- `2606.07692_12#1` (**3.3 Labels and downstream targets** (part 2)): How does the BCG-FM framework generate the target view for its self-supervised learning process?  
  -> never retrieved (embedding stage)
- `2112.12853_25#1` (**4. Discussion** (part 6)): For the study on non-invasive blood pressure monitoring in surgical patients, how many individuals were removed from the dataset due to issues like poor signal quality or cardiac arrhythmia?  
  -> reached reranker, reranker dropped it
- `2603.06221_2#0` (I. INTRODUCTION (part 2)): In the research comparing query-based and dense prediction methods for pillow-based ballistocardiography, how many held-out subjects were used to evaluate the different model configurations?  
  -> reached reranker, reranker dropped it
- `2603.06221_2#1` (I. INTRODUCTION (part 2)): What is the primary scientific contribution of the study that investigates point-set versus dense output for J-peak detection in ballistocardiography?  
  -> reached reranker, reranker dropped it
- `2211.03171_21#1` (IV. EXPERIMENTAL RESULTS (part 7)): Why did the developers of the improved Pan-Tompkins method decide to eliminate the dynamic threshold adjustment mechanism that was present in the original algorithm?  
  -> reached reranker, reranker dropped it
- `2112.12853_14#0` (_2.5. Feature selection and regression model_ (part 4)): In the study estimating systolic blood pressure from ECG and PPG during surgery, how many recent intermittent measurements were incorporated into the multiple linear regression model?  
  -> never retrieved (embedding stage)
- `2011.02231_20#0` (TABLE IV (part 2)): In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?  
  -> never retrieved (embedding stage)
- `2011.02231_20#1` (TABLE IV (part 2)): For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?  
  -> never retrieved (embedding stage)
- `2412.14376_4#0` (I. INTRODUCTION (part 4)): In the transformer-based approach for converting ballistocardiogram signals to electrocardiogram signals, why is exact waveform fidelity between the predicted and ground truth ECG considered less important than locating R-peaks?  
  -> reached reranker, reranker dropped it
