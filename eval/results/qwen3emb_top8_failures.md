# Failure analysis: qwen3emb_top8

| cause | n |
|---|---|
| ok | 26 |
| retrieval miss | 6 |
| generation miss | 4 |
| right without evidence | 4 |

## retrieval miss

- [method] **In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?** — judge: Assistant failed to find information present in reference.
- [result] **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to identify specific subject-wise model performance.
- [reasoning] **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Assistant failed to provide the required information.
- [reasoning] **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to provide the required information.
- [definition] **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required information.
- [result] **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset performance.

## generation miss

- [factual] **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find information present in reference.
- [method] **In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?** — judge: Misses the specific constraint regarding excluded metadata/physiological info.
- [method] **In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?** — judge: Assistant failed to find the specific numerical value provided.
- [method] **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: The assistant failed to provide the required information.
