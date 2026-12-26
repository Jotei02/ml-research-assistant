# Retrieval: D_t50_nocap_v2

commit `no-commit` · index `data/chroma_t50`/`ml_papers` · 104 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.827 | 0.483 |
| semantic + reranker | 0.827 | 0.483 |
| semantic top-15 (reranker ceiling) | 0.865 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 11 | 0.818 | 0.486 |
| factual | 5 | 0.800 | 0.407 |
| method | 36 | 0.833 | 0.402 |
| reasoning | 39 | 0.846 | 0.547 |
| result | 13 | 0.769 | 0.541 |

## Misses (18): start here for the failure table

- `2111.08480_38#0` (**Hypertension Classification Performance:** > Table 11): In the shallow U-Net study predicting blood pressure from PPG and ECG signals, how did the model's F1-score for classifying normotensive diastolic blood pressure compare to that of normotensive systolic blood pressure in Experiment 1?  
  -> never retrieved (embedding stage)
- `2111.08480_37#0` (**AAMI Standard:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, did the proposed system satisfy the Association for the Advancement of Medical Instrumentation guidelines?  
  -> never retrieved (embedding stage)
- `2111.08480_37#1` (**AAMI Standard:**): For the blood pressure prediction model based on PPG and ECG data, what does the wider distribution of systolic blood pressure errors compared to diastolic errors indicate about the model's performance?  
  -> never retrieved (embedding stage)
- `2404.16049_38#0` (**6 Conclusion** (part 1)): In the research comparing photoplethysmography and intra-arterial blood pressure signals for non-invasive pressure estimation, which signal type demonstrated higher accuracy and what characteristic of that signal explains this advantage?  
  -> never retrieved (embedding stage)
- `2208.08672_6#1` (II. RELATED WORK (part 4)): In the study by Brophy et al. regarding blood pressure estimation, how were the training samples processed before being fed into a network pretrained on ImageNet?  
  -> never retrieved (embedding stage)
- `2109.02755_15#1` (_B. Discussion_ (part 1)): Why does the proposed infinite impulse response filter design allow for the estimation of respiration rates using amplitude and frequency modulation methods?  
  -> never retrieved (embedding stage)
- `2401.05469_7#0` (II. DATASET (part 1)): In the smartwatch-based respiration rate estimation study, what specific device and signal type served as the ground truth reference for validating the respiratory rate measurements?  
  -> reached reranker, reranker dropped it
- `2305.14102_14#0` (_C. Model Evaluation_ (part 3)): In the deep matched filter study for ear-ECG R-peak detection, what specific metrics were tracked during training to compare the performance impact of using an ECG template versus random initialization?  
  -> reached reranker, reranker dropped it
- `2208.08672_27#0` (_E. Explanation of_ RRWaveNet _’s Effectiveness with SHAP_ (part 1)): In the compact multi-scale residual CNN designed for robust respiratory rate estimation from PPG signals, what specific interpretability technique was employed to determine which input features contributed most to the model's predictions?  
  -> never retrieved (embedding stage)
- `2005.08689_18#0` (**3.1 Classification Performance Metrics** (part 1)): In the context of the deep learning approach for ECG signal delineation, what specific metric is derived from the confusion matrix when the beta parameter is set to 1, and what two components does it balance?  
  -> never retrieved (embedding stage)
- `2005.08689_18#1` (**3.1 Classification Performance Metrics** (part 1)): For the ECG classification system described, why are metrics beyond average accuracy utilized for performance evaluation?  
  -> reached reranker, reranker dropped it
- `2111.08480_41#0` (**Performance Evaluation:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, what were the mean absolute error values for systolic and diastolic blood pressure when the model was evaluated on the external BCG dataset?  
  -> never retrieved (embedding stage)
- `2509.12518_10#1` (_B. Effect of Multi-Wavelength Fusion_): For the multi-wavelength PPG model described, which specific component of the architecture is utilized to generate systolic and diastolic blood pressure estimates during the validation and testing phases?  
  -> never retrieved (embedding stage)
- `2110.04130_13#0` (_D. Deep-learning Models_ (part 3)): In the research on using recurrent neural networks for QRS detection post-processing, what specific architectural variant of LSTM was selected and what were the primary reasons for this choice?  
  -> never retrieved (embedding stage)
- `2111.08480_49#0` (**Data Availability** (part 1)): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, where can one locate the experimental data and supplementary documentation?  
  -> never retrieved (embedding stage)
- `2111.08480_49#1` (**Data Availability** (part 1)): For the study predicting blood pressure using PPG and ECG inputs, what is the primary mechanism for accessing the raw datasets and associated files?  
  -> never retrieved (embedding stage)
- `2607.23406_1#0` (I. INTRODUCTION): In the comparative analysis of blood pressure estimation pipelines, what specific performance metrics define the BHS Grade A standard for clinical-grade accuracy?  
  -> never retrieved (embedding stage)
- `2607.23406_1#1` (I. INTRODUCTION): Why do some recent deep learning approaches for blood pressure estimation utilize electrocardiography reconstruction as an intermediate step rather than predicting directly from photoplethysmography signals?  
  -> reached reranker, reranker dropped it
