# Retrieval: D_t50_bgem3_v2

commit `no-commit` · index `data/chroma_t50_bgem3`/`ml_papers` · 104 questions

| Variant | Hit@12 | MRR@12 |
| --- | --- | --- |
| semantic only | 0.692 | 0.482 |
| semantic + reranker | 0.683 | 0.482 |
| semantic top-15 (reranker ceiling) | 0.731 | - |

By question type (reranked):

| Type | n | Hit@12 | MRR@12 |
| --- | --- | --- | --- |
| definition | 11 | 0.909 | 0.652 |
| factual | 5 | 0.400 | 0.400 |
| method | 36 | 0.694 | 0.395 |
| reasoning | 39 | 0.692 | 0.563 |
| result | 13 | 0.538 | 0.366 |

## Misses (33): start here for the failure table

- `2101.09144_21#0` (3.5. Heart Rate Detection (part 1)): In the study comparing heart rate detection algorithms on ballistocardiogram signals, what specific time window and step size were used for computing the heart rate, and what factor influenced this selection?  
  -> never retrieved (embedding stage)
- `2111.08480_38#0` (**Hypertension Classification Performance:** > Table 11): In the shallow U-Net study predicting blood pressure from PPG and ECG signals, how did the model's F1-score for classifying normotensive diastolic blood pressure compare to that of normotensive systolic blood pressure in Experiment 1?  
  -> never retrieved (embedding stage)
- `2111.08480_37#0` (**AAMI Standard:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, did the proposed system satisfy the Association for the Advancement of Medical Instrumentation guidelines?  
  -> never retrieved (embedding stage)
- `2111.08480_37#1` (**AAMI Standard:**): For the blood pressure prediction model based on PPG and ECG data, what does the wider distribution of systolic blood pressure errors compared to diastolic errors indicate about the model's performance?  
  -> never retrieved (embedding stage)
- `2404.16049_38#0` (**6 Conclusion** (part 1)): In the research comparing photoplethysmography and intra-arterial blood pressure signals for non-invasive pressure estimation, which signal type demonstrated higher accuracy and what characteristic of that signal explains this advantage?  
  -> never retrieved (embedding stage)
- `2109.02755_15#1` (_B. Discussion_ (part 1)): Why does the proposed infinite impulse response filter design allow for the estimation of respiration rates using amplitude and frequency modulation methods?  
  -> never retrieved (embedding stage)
- `1903.02262_34#1` (**Predictions for blood pressure**): How does the predictive performance for diastolic blood pressure compare when using pulse arrival times versus pulse transit times as inputs in the study on aortic pulse wave velocity and blood pressure estimation?  
  -> never retrieved (embedding stage)
- `2111.08480_48#0` (**V. Conclusion** (part 1)): In the research utilizing a shallow U-Net for blood pressure estimation, what was the mean absolute error for systolic and diastolic pressure when the model relied solely on photoplethysmogram signals and their first two derivatives, excluding electrocardiogram data?  
  -> never retrieved (embedding stage)
- `2111.08480_48#1` (**V. Conclusion** (part 1)): Why do the authors suggest that the proposed blood pressure prediction framework is particularly suitable for deployment in resource-constrained environments or mobile applications?  
  -> never retrieved (embedding stage)
- `2509.12518_2#0` (I. INTRODUCTION (part 2)): In the framework for estimating blood pressure from multi-wavelength photoplethysmography signals, what specific training strategy is employed to ensure the model learns features that are independent of individual subjects?  
  -> never retrieved (embedding stage)
- `2101.09144_37#0` (5.3. DataSet3): In the study comparing heart rate detection algorithms using ballistocardiogram signals, what was the overall precision achieved on the third dataset, and how does this compare to previous frequency-domain fusion methods?  
  -> reached reranker, reranker dropped it
- `2101.09144_37#1` (5.3. DataSet3): What do the consistent results from the three heart rate detection methods imply about the applicability of ballistocardiogram templates across different experimental conditions?  
  -> never retrieved (embedding stage)
- `2410.04366_6#1` (_B. Network Architecture_ (part 1)): Why does the RespDiff model utilize a bidirectional recurrent neural network for processing the input features during respiratory estimation?  
  -> never retrieved (embedding stage)
- `2101.09144_22#0` (3.5. Heart Rate Detection (part 2)): In the research comparing heart rate detection algorithms using ballistocardiogram signals, which specific wavelet names were adopted for the continuous wavelet transform analysis?  
  -> never retrieved (embedding stage)
- `2112.04369_31#1` (_B. Energy Consumption of Test Benches in PULP_ (part 1)): How does the adaptive R-peak detection mechanism adjust its energy consumption and algorithm selection in response to changing exercise intensities and ECG stability in a best-case scenario subject?  
  -> never retrieved (embedding stage)
- `2408.09513_3#1` (I. INTRODUCTION (part 2)): Why did the researchers develop an algorithm for detecting aortic opening and mitral closure that relies exclusively on seismocardiography signals instead of combining them with electrocardiogram data?  
  -> reached reranker, reranker dropped it
- `2401.05469_18#1` (_C. Base-line methods_ (part 2)): How does the hybrid A-P Synthesis method handle scenarios where both the PPG-based and accelerometer-based algorithms produce low-quality respiration rate estimates?  
  -> never retrieved (embedding stage)
- `2208.08672_27#0` (_E. Explanation of_ RRWaveNet _’s Effectiveness with SHAP_ (part 1)): In the compact multi-scale residual CNN designed for robust respiratory rate estimation from PPG signals, what specific interpretability technique was employed to determine which input features contributed most to the model's predictions?  
  -> never retrieved (embedding stage)
- `1903.02262_31#0` (**5 Results**): In the research utilizing Gaussian process regression to estimate aortic pulse wave velocity and blood pressure metrics, what statistical measure was employed to assess the agreement between the model's outputs and the actual ground truth values?  
  -> never retrieved (embedding stage)
- `2005.08689_18#1` (**3.1 Classification Performance Metrics** (part 1)): For the ECG classification system described, why are metrics beyond average accuracy utilized for performance evaluation?  
  -> never retrieved (embedding stage)
- `2401.05469_6#1` (I. INTRODUCTION (part 5)): For the system that combines PPG with accelerometer and gyroscope data to estimate breathing rates, what specific signal processing technique is applied to the inertial sensor data before it enters the neural network?  
  -> never retrieved (embedding stage)
- `2112.04369_14#0` (_A. Preprocessing, REWARD and Error Detection_ (part 3)): In the adaptive R-peak detection system for wearable ECG sensors, what does the analysis of RR ratio variability suggest about differences between individual patients versus fluctuations within a single patient?  
  -> reached reranker, reranker dropped it
- `2111.08480_41#0` (**Performance Evaluation:**): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, what were the mean absolute error values for systolic and diastolic blood pressure when the model was evaluated on the external BCG dataset?  
  -> never retrieved (embedding stage)
- `2111.08480_0#0` (abstract): In the research utilizing a shallow autoencoder to estimate blood pressure from PPG and ECG signals, what were the mean absolute error values achieved for systolic and diastolic blood pressure on the independent test set derived from the MIMIC-II database?  
  -> never retrieved (embedding stage)
- `2005.08689_5#1` (**2.1 Dataset**): For the ECG delineation model evaluation, which dataset served as the testing ground, and what software tool was employed to process the signal data and annotations?  
  -> reached reranker, reranker dropped it
- `2509.12518_10#1` (_B. Effect of Multi-Wavelength Fusion_): For the multi-wavelength PPG model described, which specific component of the architecture is utilized to generate systolic and diastolic blood pressure estimates during the validation and testing phases?  
  -> never retrieved (embedding stage)
- `2101.09144_39#0` (6. Conclusion): In the comparative analysis of heart rate detection from ballistocardiogram signals, why did the template matching approach fail to process certain subjects from the independent public dataset?  
  -> never retrieved (embedding stage)
- `2110.04130_13#0` (_D. Deep-learning Models_ (part 3)): In the research on using recurrent neural networks for QRS detection post-processing, what specific architectural variant of LSTM was selected and what were the primary reasons for this choice?  
  -> never retrieved (embedding stage)
- `2110.04130_13#1` (_D. Deep-learning Models_ (part 3)): For the study optimizing GRU configurations for ECG signal processing, what specific structural and temporal parameters were varied to determine the best model setup?  
  -> never retrieved (embedding stage)
- `2111.08480_49#0` (**Data Availability** (part 1)): In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, where can one locate the experimental data and supplementary documentation?  
  -> reached reranker, reranker dropped it
- `2111.08480_49#1` (**Data Availability** (part 1)): For the study predicting blood pressure using PPG and ECG inputs, what is the primary mechanism for accessing the raw datasets and associated files?  
  -> never retrieved (embedding stage)
- `2109.02755_8#1` (_C. Principal Component Analysis_): How does the proposed method handle the overlapping regions within the reconstructed photoplethysmography signal before final output?  
  -> never retrieved (embedding stage)
- `2607.23406_1#0` (I. INTRODUCTION): In the comparative analysis of blood pressure estimation pipelines, what specific performance metrics define the BHS Grade A standard for clinical-grade accuracy?  
  -> never retrieved (embedding stage)
