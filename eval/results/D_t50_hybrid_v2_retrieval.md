# Retrieval: D_t50_hybrid_v2

commit `no-commit` · index `data/chroma_t50`/`ml_papers` · 104 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.827 | 0.483 |
| semantic + reranker | 0.894 | 0.515 |
| semantic top-15 (reranker ceiling) | 0.865 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 11 | 1.000 | 0.526 |
| factual | 5 | 0.800 | 0.232 |
| method | 36 | 0.889 | 0.429 |
| reasoning | 39 | 0.923 | 0.632 |
| result | 13 | 0.769 | 0.500 |

## Misses (11): start here for the failure table

- `2111.08480_38#0` (**Hypertension Classification Performance:** > Table 11): In the shallow U-Net study predicting blood pressure from PPG and ECG signals, how did the model's F1-score for classifying normotensive diastolic blood pressure compare to that of normotensive systolic blood pressure in Experiment 1?  
  -> never retrieved (embedding stage)
- `2111.08480_37#0` (**AAMI Standard:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, did the proposed system satisfy the Association for the Advancement of Medical Instrumentation guidelines?  
  -> never retrieved (embedding stage)
- `2111.08480_37#1` (**AAMI Standard:**): For the blood pressure prediction model based on PPG and ECG data, what does the wider distribution of systolic blood pressure errors compared to diastolic errors indicate about the model's performance?  
  -> never retrieved (embedding stage)
- `2404.16049_38#0` (**6 Conclusion** (part 1)): In the research comparing photoplethysmography and intra-arterial blood pressure signals for non-invasive pressure estimation, which signal type demonstrated higher accuracy and what characteristic of that signal explains this advantage?  
  -> never retrieved (embedding stage)
- `2208.08672_27#0` (_E. Explanation of_ RRWaveNet _’s Effectiveness with SHAP_ (part 1)): In the compact multi-scale residual CNN designed for robust respiratory rate estimation from PPG signals, what specific interpretability technique was employed to determine which input features contributed most to the model's predictions?  
  -> never retrieved (embedding stage)
- `2111.08480_41#0` (**Performance Evaluation:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, what were the mean absolute error values for systolic and diastolic blood pressure when the model was evaluated on the external BCG dataset?  
  -> never retrieved (embedding stage)
- `2005.08689_5#1` (**2.1 Dataset**): For the ECG delineation model evaluation, which dataset served as the testing ground, and what software tool was employed to process the signal data and annotations?  
  -> reached reranker, reranker dropped it
- `2509.12518_10#1` (_B. Effect of Multi-Wavelength Fusion_): For the multi-wavelength PPG model described, which specific component of the architecture is utilized to generate systolic and diastolic blood pressure estimates during the validation and testing phases?  
  -> never retrieved (embedding stage)
- `2110.04130_13#0` (_D. Deep-learning Models_ (part 3)): In the research on using recurrent neural networks for QRS detection post-processing, what specific architectural variant of LSTM was selected and what were the primary reasons for this choice?  
  -> never retrieved (embedding stage)
- `2111.08480_49#0` (**Data Availability** (part 1)): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, where can one locate the experimental data and supplementary documentation?  
  -> never retrieved (embedding stage)
- `2111.08480_49#1` (**Data Availability** (part 1)): For the study predicting blood pressure using PPG and ECG inputs, what is the primary mechanism for accessing the raw datasets and associated files?  
  -> never retrieved (embedding stage)
