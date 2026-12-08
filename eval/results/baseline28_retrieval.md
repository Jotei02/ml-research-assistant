# Retrieval: baseline28

commit `0861d86+dirty` · index `data/chroma`/`ml_papers` · 98 questions

| Variant | Hit@5 | MRR@5 |
| --- | --- | --- |
| semantic only | 0.490 | 0.371 |
| semantic + reranker | 0.561 | 0.440 |
| semantic top-15 (reranker ceiling) | 0.673 | - |

By question type (reranked):

| Type | n | Hit@5 | MRR@5 |
| --- | --- | --- | --- |
| definition | 5 | 0.400 | 0.300 |
| factual | 18 | 0.500 | 0.389 |
| method | 27 | 0.667 | 0.509 |
| reasoning | 37 | 0.541 | 0.437 |
| result | 11 | 0.545 | 0.427 |

## Misses (43): start here for the failure table

- `2111.14558_14#0` (_E. Comparison with existing approaches_ (part 1)): In the study proposing BP-Net for continuous blood pressure estimation, what specific limitation of Harfiya et al.'s approach makes it unsuitable for deployment on edge devices?  
  -> never retrieved (embedding stage)
- `2111.14558_14#1` (_E. Comparison with existing approaches_ (part 1)): How does the BP-Net architecture differ from the method proposed by Ibtehaz et al. in terms of model structure and computational requirements?  
  -> never retrieved (embedding stage)
- `2603.06221_8#1` (_A. Event accuracy versus count fidelity_): Why do the set-based models in this ballistocardiography research exhibit lower count error compared to dense output models?  
  -> never retrieved (embedding stage)
- `2112.12853_12#0` (_2.5. Feature selection and regression model_ (part 2)): In the systolic blood pressure estimation study using ECG and PPG during surgery, what fallback strategy is employed when no features from any category demonstrate a strong correlation with SBP?  
  -> never retrieved (embedding stage)
- `2401.05452_14#0` (_A. Transformer model for ABP waveform synthesis_ (part 1)): In the research proposing a transformer-based approach for generating arterial blood pressure signals from photoplethysmography data, what specific analogy to natural language processing tasks motivated the selection of this architecture?  
  -> reached reranker, reranker dropped it
- `2502.19167_33#0` (VI. SUMMARY): What factor was identified as a primary contributor to dataset drifts in blood pressure prediction models, and what technique was explored to mitigate this issue?  
  -> never retrieved (embedding stage)
- `1706.03373_3#0` (I. INTRODUCTION (part 3)): In systems that use ballistocardiograms for heart rate monitoring, why is there a temporal discrepancy between the electrical signals from an ECG and the mechanical signals from the BCG?  
  -> reached reranker, reranker dropped it
- `2603.06221_9#0` (_B. Subject heterogeneity and DN_): In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?  
  -> never retrieved (embedding stage)
- `2112.12853_15#0` (_2.6. Performance comparisons with other methods_): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what clinical baseline was used to represent the standard practice of relying on the most recent intermittent measurement?  
  -> never retrieved (embedding stage)
- `2601.00081_60#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 6)): Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?  
  -> never retrieved (embedding stage)
- `2602.04725_6#0` (1 INTRODUCTION (part 4)): In the research focusing on cuffless blood pressure estimation using photoplethysmography, what specific physiological and demographic criteria were used to filter the NBPDB dataset from larger public repositories?  
  -> reached reranker, reranker dropped it
- `2602.04725_6#1` (1 INTRODUCTION (part 4)): For the study that benchmarks neural architectures for PPG-based blood pressure estimation, which specific demographic variables were incorporated into the models to assess their impact on accuracy and generalization?  
  -> reached reranker, reranker dropped it
- `1808.04804_8#0` (1 Wavelet transform (part 3)): In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?  
  -> never retrieved (embedding stage)
- `2606.07692_14#0` (**4.1 Self-supervised pretraining** (part 2)): In the BCG-FM foundation model for cardiac health sensing, how were positive training pairs constructed to ensure they shared physiological context while varying in nightly conditions?  
  -> never retrieved (embedding stage)
- `2606.07692_14#1` (**4.1 Self-supervised pretraining** (part 2)): What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?  
  -> never retrieved (embedding stage)
- `2502.19167_20#0` (_B. Performance evaluation within PulseDB_ (part 1)): In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?  
  -> never retrieved (embedding stage)
- `2502.19167_20#1` (_B. Performance evaluation within PulseDB_ (part 1)): Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?  
  -> never retrieved (embedding stage)
- `2601.00081_56#0` (**Limitations and future direc-** > **9.4 Machine learning** (part 2)): In the cuffless blood pressure monitoring study using physics-informed neural networks, why did the researchers choose to apply electrodes directly to unprepared skin rather than using saline solution to improve contact impedance?  
  -> reached reranker, reranker dropped it
- `2601.00081_56#1` (**Limitations and future direc-** > **9.4 Machine learning** (part 2)): For the dataset involving interventions like the cold pressor test and Valsalva maneuver, what was the rationale behind including these dynamic segments in both the training and test sets instead of isolating them?  
  -> never retrieved (embedding stage)
- `2210.11415_7#0` (**3.1. Network Architecture** (part 2)): In the heart rate estimation framework described, what specific operations are performed on the E tensor after the MHCA module to generate the final output?  
  -> never retrieved (embedding stage)
- `2112.12853_3#0` (**1. Introduction** (part 2)): In research estimating systolic blood pressure from ECG and PPG signals during surgery, what is the physiological relationship between pulse wave velocity and pulse arrival time?  
  -> never retrieved (embedding stage)
- `2112.12853_3#1` (**1. Introduction** (part 2)): Beyond pulse arrival time, which specific characteristics derived from photoplethysmography signals have been explored for their correlation with blood pressure?  
  -> never retrieved (embedding stage)
- `2101.01666_9#1` (I. INTRODUCTION (part 8)): Why is it critical to minimize false alarm rates in ECG monitoring systems, particularly for patients in intensive care units?  
  -> never retrieved (embedding stage)
- `2608.26325_46#0` (**4 DISCUSSION** (part 4)): In the calibration-free blood pressure estimation study using Google Pixel Watch data, how did the model's accuracy for diastolic blood pressure differ between participants with obesity and those without?  
  -> never retrieved (embedding stage)
- `2502.19167_25#0` (_B. Performance evaluation within PulseDB_ (part 6)): In the benchmarking study for photoplethysmography-based blood pressure estimation, what was the average reduction in mean absolute error for systolic and diastolic blood pressure when importance weighting was applied during training?  
  -> reached reranker, reranker dropped it
- `2608.26325_30#0` (_2.9.2 International Standards_): In the research on cuffless blood pressure estimation using multimodal ECG and PPG fusion, what specific performance thresholds must a device meet according to the Association for the Advancement of the Medical Instrumentation to be considered compliant?  
  -> reached reranker, reranker dropped it
- `2608.26325_27#0` (_2.8.2 Data Preparation_): In the calibration-free blood pressure estimation study using Google Pixel Watch data, what specific encoding technique was applied to categorical demographic variables like sex and race, and what was the rationale behind this choice?  
  -> reached reranker, reranker dropped it
- `2606.07692_12#0` (**3.3 Labels and downstream targets** (part 2)): In the BCG-FM foundation model for cardiac sensing, what specific hyperparameters were configured for the hidden layer and dropout rate, and which dimensionality was used for the downstream feature projection?  
  -> reached reranker, reranker dropped it
- `2606.07692_12#1` (**3.3 Labels and downstream targets** (part 2)): How does the BCG-FM framework generate the target view for its self-supervised learning process?  
  -> never retrieved (embedding stage)
- `2112.12853_25#0` (**4. Discussion** (part 6)): In the research estimating systolic blood pressure from ECG and PPG signals during surgery, what was the rationale for simulating intermittent measurements using continuous data rather than relying on direct cuff-based readings?  
  -> reached reranker, reranker dropped it
- `2112.12853_25#1` (**4. Discussion** (part 6)): For the study on non-invasive blood pressure monitoring in surgical patients, how many individuals were removed from the dataset due to issues like poor signal quality or cardiac arrhythmia?  
  -> reached reranker, reranker dropped it
- `2203.16339_2#0` (I. INTRODUCTION (part 2)): In the research proposing TimePPG for heart-rate estimation, what is the mean absolute error achieved by the most compact model variant, and how many trainable parameters does it contain?  
  -> never retrieved (embedding stage)
- `2401.05452_16#0` (_B. Frequency-domain linear/non-linear regression model for ABP waveform synthesis_ (part 1)): In the transformer-based approach for synthesizing arterial blood pressure waveforms from photoplethysmography signals, what is the rationale for converting the input data into the frequency domain before processing?  
  -> never retrieved (embedding stage)
- `2603.06221_2#0` (I. INTRODUCTION (part 2)): In the research comparing query-based and dense prediction methods for pillow-based ballistocardiography, how many held-out subjects were used to evaluate the different model configurations?  
  -> never retrieved (embedding stage)
- `2603.06221_2#1` (I. INTRODUCTION (part 2)): What is the primary scientific contribution of the study that investigates point-set versus dense output for J-peak detection in ballistocardiography?  
  -> never retrieved (embedding stage)
- `1903.08912_7#1` (_A. Network design_): Why does the PPGnet model incorporate Long Short Term Memory units alongside Convolutional Neural Networks for processing photoplethysmogram data?  
  -> never retrieved (embedding stage)
- `2112.12853_14#0` (_2.5. Feature selection and regression model_ (part 4)): In the study estimating systolic blood pressure from ECG and PPG during surgery, how many recent intermittent measurements were incorporated into the multiple linear regression model?  
  -> never retrieved (embedding stage)
- `2011.02231_20#0` (TABLE IV (part 2)): In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?  
  -> never retrieved (embedding stage)
- `2011.02231_20#1` (TABLE IV (part 2)): For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?  
  -> never retrieved (embedding stage)
- `1808.04804_14#0` (2.2.2 QRS primary boundaries): In the wavelet-based ECG analysis method described, what specific verification step is taken to prevent errors when delineating QRS complexes with complex morphologies, such as an M-shape?  
  -> never retrieved (embedding stage)
- `2401.12783_23#0` (**Others**): Beyond traditional cardiovascular monitoring, what broader clinical categories have emerged as application areas for deep learning models analyzing PPG signals?  
  -> never retrieved (embedding stage)
- `2412.14376_4#0` (I. INTRODUCTION (part 4)): In the transformer-based approach for converting ballistocardiogram signals to electrocardiogram signals, why is exact waveform fidelity between the predicted and ground truth ECG considered less important than locating R-peaks?  
  -> never retrieved (embedding stage)
- `2204.08989_5#0` (II. RELATED WORKS (part 2)): In the BeliefPPG framework for heart rate estimation, what mechanism is employed to refine estimates over time by leveraging the statistical distribution of heart rate changes?  
  -> never retrieved (embedding stage)
