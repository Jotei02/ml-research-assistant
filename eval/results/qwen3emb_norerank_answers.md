# Answer eval: qwen3emb_norerank

```
{
 "label": "qwen3emb_norerank",
 "git": "0861d86+dirty",
 "judge": "gemma4:26b",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "none"
}
```

| metric | value |
|---|---|
| n_in | 40 |
| n_oos | 25 |
| correct | 0.625 |
| cited_gold_paper | 0.85 |
| routed_local_in | 0.85 |
| oos_declined | 0.52 |
| oos_declined_near_miss | 0.462 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 32.3 |
| correct_by_type | {'reasoning': 0.733, 'method': 0.455, 'result': 0.5, 'factual': 0.75, 'definition': 0.75} |

## Wrong in-corpus answers

- **In the study proposing BP-Net for continuous blood pressure estimation, what specific limitation of Harfiya et al.'s approach makes it unsuitable for deployment on edge devices?** — judge: The answer is a system error, not a response. (cited gold paper: 0)
- **How does the BP-Net architecture differ from the method proposed by Ibtehaz et al. in terms of model structure and computational requirements?** — judge: The answer is a system error message. (cited gold paper: 0)
- **What are the primary practical and physiological limitations of using pulse transit time derived from combined PPG and ECG signals for continuous blood pressure monitoring?** — judge: The answer is a technical error message. (cited gold paper: 0)
- **How strong is the statistical relationship between pulse transit time and systolic or diastolic blood pressure measurements according to previous experimental research?** — judge: The answer is a technical connection error. (cited gold paper: 0)
- **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the systolic blood pressure estimation study using ECG and PPG during surgery, what fallback strategy is employed when no features from any category demonstrate a strong correlation with SBP?** — judge: Failed to provide the specific fallback strategy mentioned. (cited gold paper: 1)
- **In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?** — judge: Assistant failed to find the specific BMI threshold information. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to identify specific best models per individual subject. (cited gold paper: 1)
- **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?** — judge: Misses the key fact about excluding metadata/physiological info. (cited gold paper: 1)
- **In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?** — judge: Assistant failed to find the specific numerical value provided. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Failed to provide the answer found in reference. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required information. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding MIMIC vs Vital. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — It explicitly noted the focus was on physiological signals.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not state papers do not cover it.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — Yes, it explicitly stated the local papers don't cover it.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely attributes general knowledge to the local knowledge base.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Yes, it explicitly stated the local papers don't cover it.
- [near_miss] **how is sleep apnea detected from ECG** — It explicitly stated the local knowledge base lacks information.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the retrieved excerpts lack information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Explicitly stated it cannot based on local knowledge base.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly stated the local papers do not cover it.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claims the answer is based on local knowledge.
