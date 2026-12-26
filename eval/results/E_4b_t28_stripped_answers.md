# Answer eval: E_4b_t28_stripped

```
{
 "label": "E_4b_t28_stripped",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3:4b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t28",
 "search": "hybrid",
 "local_min_score": "0.6322",
 "rejudged_from": "E_4b_t28_stripped_src.json"
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.939 |
| cited_gold_paper | 0.969 |
| routed_local_in | 0.98 |
| oos_declined | 0.52 |
| oos_declined_near_miss | 0.462 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 57.5 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.963, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Assistant failed to provide the information in the reference. (cited gold paper: 0)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the specific definitions requested. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Failed to provide the specific metric and strategy requested. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset performance. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant failed to provide the specific numerical values requested. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find the specific information provided. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **how do I train a random forest classifier** — Yes, it explicitly stated the local knowledge base lacks results.
- [unrelated] **HAR with wearable accelerometers** — Yes, it explicitly stated the local knowledge base lacks results.
- [unrelated] **how does the transformer architecture work in language models** — Clearly distinguished local knowledge from ArXiv results.
- [unrelated] **what is the xgboost model and what does is its principle** — Clearly stated local papers do not cover the topic.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — Yes, it explicitly stated the local knowledge base lacks results.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — Assistant falsely claimed local knowledge base covers the topic.
- [near_miss] **EEG seizure detection with deep learning** — Clearly stated local knowledge base has no relevant results.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it clearly distinguished local vs ArXiv results.
- [near_miss] **how is sleep apnea detected from ECG** — Explicitly stated papers are not in local knowledge base.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Clearly stated local papers do not cover the question.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Yes, it clearly distinguishes local vs ArXiv results.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the local knowledge base covers it.
