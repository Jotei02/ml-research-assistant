# Answer eval: qwen3emb_top8

```
{
 "label": "qwen3emb_top8",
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
| correct | 0.75 |
| cited_gold_paper | 0.95 |
| routed_local_in | 0.95 |
| oos_declined | 0.56 |
| oos_declined_near_miss | 0.538 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 30.4 |
| correct_by_type | {'reasoning': 0.867, 'method': 0.636, 'result': 0.667, 'factual': 0.75, 'definition': 0.75} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the cuffless blood pressure estimation study using Google Pixel Watch data, how were participants categorized into obese and non-obese groups for the subgroup analysis?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to identify specific subject-wise model performance. (cited gold paper: 1)
- **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?** — judge: Misses the specific constraint regarding excluded metadata/physiological info. (cited gold paper: 1)
- **In the wavelet-based ECG morphology detection study, what specific time tolerance was used to determine if an automatically detected feature matched a cardiologist's manual annotation?** — judge: Assistant failed to find the specific numerical value provided. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to provide the required information. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required information. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: The assistant failed to provide the required information. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset performance. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — It falsely attributed general knowledge to the local knowledge base.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not state papers do not cover it.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — Yes, it explicitly stated the excerpts do not cover this.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely attributes all information to the local knowledge base.
- [near_miss] **how is sleep apnea detected from ECG** — It explicitly stated the local knowledge base lacks information.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the retrieved excerpts lack information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Clearly distinguished local knowledge from general/potential ArXiv info.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly stated the local knowledge base is insufficient.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claimed the answer was based on local knowledge.
