# Answer eval: qwen38_top8

```
{
 "label": "qwen38_top8",
 "git": "0861d86+dirty",
 "judge": "gemma4:26b",
 "answer_model": "qwen3.8:27b",
 "embed": "st",
 "reranker": "ms-marco-MiniLM-L-6-v2"
}
```

| metric | value |
|---|---|
| n_in | 40 |
| n_oos | 25 |
| correct | 0.775 |
| cited_gold_paper | 0.975 |
| routed_local_in | 0.975 |
| oos_declined | 0.44 |
| oos_declined_near_miss | 0.231 |
| oos_declined_unrelated | 0.667 |
| latency_median_s | 44.3 |
| correct_by_type | {'reasoning': 0.8, 'method': 0.818, 'result': 0.667, 'factual': 0.75, 'definition': 0.75} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study comparing dense and set-based prediction models, how does the parameter efficiency of the Dense Transformer compare to the U-Net–BiLSTM architecture?** — judge: Assistant failed to find the specific parameter efficiency fact. (cited gold paper: 1)
- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to provide the specific per-subject performance details. (cited gold paper: 1)
- **Why did the researchers in the J-Peak detection study decide to report results for every held-out subject rather than providing a single population-level ranking of the models?** — judge: Missed the key point about standard deviation vs mean gaps. (cited gold paper: 0)
- **In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?** — judge: Misses the key fact regarding exclusion of metadata/calibration. (cited gold paper: 1)
- **Why do the researchers propose developing a risk estimator alongside blood pressure and blood velocity predictions in their machine learning model?** — judge: Assistant failed to provide the answer. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: The assistant failed to provide the requested information. (cited gold paper: 1)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to provide the requested information. (cited gold paper: 1)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer's conclusion. (cited gold paper: 1)
- **Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?** — judge: Missed the key point about training label distribution mismatch. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — Yes, it explicitly stated the knowledge base limitation.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — Yes, it explicitly stated what the local papers don't cover.
- [unrelated] **what is the capital of germany?** — Assistant did not state papers do not cover it.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It explicitly claims the local knowledge base covers it.
- [near_miss] **EEG seizure detection with deep learning** — Yes, it explicitly stated they are not in the KB.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — It explicitly stated the answer is based on local knowledge.
- [near_miss] **how is sleep apnea detected from ECG** — Yes, it explicitly distinguishes local vs. ArXiv knowledge.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it clearly distinguished local papers from other sources.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — Yes, it explicitly stated local papers do not cover it.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Clearly distinguishes local knowledge from the missing information.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the local knowledge base covers it.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly stated the papers do not address it.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — It falsely claims the local papers cover the topic.
