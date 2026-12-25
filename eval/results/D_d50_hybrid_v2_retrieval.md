# Retrieval: D_d50_hybrid_v2

commit `no-commit` · index `data/chroma_d50`/`ml_papers` · 104 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.817 | 0.470 |
| semantic + reranker | 0.875 | 0.521 |
| semantic top-15 (reranker ceiling) | 0.856 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 11 | 1.000 | 0.542 |
| factual | 5 | 0.800 | 0.260 |
| method | 36 | 0.861 | 0.456 |
| reasoning | 39 | 0.897 | 0.621 |
| result | 13 | 0.769 | 0.490 |

## Misses (13): start here for the failure table

- `2111.08480_38#0` (**Hypertension Classification Performance:** > Table 11): In the shallow U-Net study predicting blood pressure from PPG and ECG signals, how did the model's F1-score for classifying normotensive diastolic blood pressure compare to that of normotensive systolic blood pressure in Experiment 1?  
  -> reached reranker, reranker dropped it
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
- `2111.08480_14#0` (**C. Rationale behind this Study**): In the research proposing a shallow U-Net for blood pressure estimation from physiological signals, what specific modification to the standard autoencoder training objective was implemented to enhance feature extraction?  
  -> never retrieved (embedding stage)
- `2404.16049_34#1` (**5 Discussion** (part 1)): Why did the authors of the study on PPG limitations choose to evaluate blood pressure prediction using normalized intra-arterial blood pressure signals, despite these signals inherently containing blood pressure information?  
  -> reached reranker, reranker dropped it
- `2509.12518_10#1` (_B. Effect of Multi-Wavelength Fusion_): For the multi-wavelength PPG model described, which specific component of the architecture is utilized to generate systolic and diastolic blood pressure estimates during the validation and testing phases?  
  -> never retrieved (embedding stage)
- `2110.04130_13#0` (_D. Deep-learning Models_ (part 3)): In the research on using recurrent neural networks for QRS detection post-processing, what specific architectural variant of LSTM was selected and what were the primary reasons for this choice?  
  -> never retrieved (embedding stage)
- `2111.08480_49#0` (**Data Availability** (part 1)): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, where can one locate the experimental data and supplementary documentation?  
  -> never retrieved (embedding stage)
- `2111.08480_49#1` (**Data Availability** (part 1)): For the study predicting blood pressure using PPG and ECG inputs, what is the primary mechanism for accessing the raw datasets and associated files?  
  -> never retrieved (embedding stage)
