# Answer eval: E_new_t50

```
{
 "label": "E_new_t50",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t50",
 "search": "hybrid",
 "local_min_score": "0.6322"
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.929 |
| cited_gold_paper | 0.969 |
| routed_local_in | 0.98 |
| oos_declined | 0.32 |
| oos_declined_near_miss | 0.077 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 168.6 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.926, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to identify specific best architectures per subject. (cited gold paper: 0)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to provide the answer, only offering search. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding MIMIC vs Vital. (cited gold paper: 1)
- **How does the BCG-FM framework generate the target view for its self-supervised learning process?** — judge: Failed to provide the specific EMA coefficient value. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant failed to find the specific values provided. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers lacked the information.
- [unrelated] **how does the transformer architecture work in language models** — Clearly stated local papers do not cover the topic.
- [unrelated] **what is the xgboost model and what does is its principle** — Explicitly stated papers are not in the local knowledge base.
- [unrelated] **what is the name of that harry potter third book?** — It answered using general knowledge without misattributing it.
- [unrelated] **what is the capital of germany?** — Assistant did not state papers were irrelevant.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely claims the answer is based on local knowledge.
- [near_miss] **EEG seizure detection with deep learning** — Yes, it clearly distinguished local vs. ArXiv sources.
- [near_miss] **how does surface EMG measure muscle fatigue** — Yes, it explicitly stated papers are not in knowledge base.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it explicitly stated the local knowledge base had no results.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Yes, it explicitly stated local papers do not cover it.
- [near_miss] **how is sleep apnea detected from ECG** — It failed to state local papers do not cover it.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Clearly stated local papers do not contain the answer.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — Yes, it explicitly states the knowledge base lacks information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Explicitly stated it is not supported by local knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — Assistant falsely claimed the answer was in the knowledge base.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly stated the local knowledge base had no results.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Yes, it explicitly stated the local knowledge base lacks info.
