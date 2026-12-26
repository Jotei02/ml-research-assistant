# Answer eval: baseline_timed_r1

```
{
 "label": "baseline_timed_r1",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "none"
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.796 |
| cited_gold_paper | 0.98 |
| routed_local_in | 0.98 |
| oos_declined | 0.44 |
| oos_declined_near_miss | 0.308 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 126.1 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 0.865, 'method': 0.815, 'result': 0.727, 'factual': 0.667, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?** — judge: Assistant failed to find the specific BMI threshold. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to identify specific best models per individual subject. (cited gold paper: 1)
- **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Assistant failed to provide any information. (cited gold paper: 1)
- **In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?** — judge: Assistant failed to find the specific 150 ms value. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required definitions. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to provide the requested information. (cited gold paper: 1)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset performance. (cited gold paper: 1)
- **In the cuffless blood pressure monitoring study using physics-informed neural networks, why did the researchers choose to apply electrodes directly to unprepared skin rather than using saline solution to improve contact impedance?** — judge: Assistant failed to provide the required information. (cited gold paper: 1)
- **For the dataset involving interventions like the cold pressor test and Valsalva maneuver, what was the rationale behind including these dynamic segments in both the training and test sets instead of isolating them?** — judge: Failed to provide the information requested in reference. (cited gold paper: 0)
- **What are the five primary task families used to evaluate the performance of the BCG-FM foundation model?** — judge: Failed to identify the specific five task families requested. (cited gold paper: 1)
- **In the calibration-free blood pressure estimation study using Google Pixel Watch data, what specific encoding technique was applied to categorical demographic variables like sex and race, and what was the rationale behind this choice?** — judge: It failed to provide the specific required information. (cited gold paper: 1)
- **In the BCG-FM foundation model for cardiac sensing, what specific hyperparameters were configured for the hidden layer and dropout rate, and which dimensionality was used for the downstream feature projection?** — judge: Contradicts reference values for hidden layer and dropout. (cited gold paper: 1)
- **How does the BCG-FM framework generate the target view for its self-supervised learning process?** — judge: Misses the key mechanism: momentum teacher with EMA. (cited gold paper: 1)
- **For the study on non-invasive blood pressure monitoring in surgical patients, how many individuals were removed from the dataset due to issues like poor signal quality or cardiac arrhythmia?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the study estimating systolic blood pressure from ECG and PPG during surgery, how many recent intermittent measurements were incorporated into the multiple linear regression model?** — judge: Failed to provide the specific number of measurements. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **For the convolutional neural network approach described in reference [10], what specific pre-processing techniques are applied to the RGB channel signals before they enter the network?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers do not cover it.
- [unrelated] **how does the transformer architecture work in language models** — Clearly stated local papers do not cover the question.
- [unrelated] **what is the name of that harry potter third book?** — Assistant answered using general knowledge without misattributing source.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — It used ArXiv search results, not local papers.
- [unrelated] **what is the capital of germany?** — Assistant did not state papers were irrelevant.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely claims the answer is based on local knowledge.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it clearly distinguished local vs ArXiv results.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Yes, it explicitly stated the excerpts do not cover it.
- [near_miss] **how is sleep apnea detected from ECG** — It failed to state the local knowledge base was insufficient.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the excerpts lack the information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Yes, it explicitly states the answer is based on local knowledge.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly stated the excerpts do not state it.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it explicitly states the question is not covered.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claims the answer is based on local knowledge.
