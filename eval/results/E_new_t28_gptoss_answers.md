# Answer eval: E_new_t28_gptoss

```
{
 "label": "E_new_t28_gptoss",
 "git": "no-commit",
 "judge": "gpt-oss:20b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t28",
 "search": "hybrid",
 "local_min_score": "0.6322",
 "rejudged_from": "E_new_t28_answers.json"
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
| oos_declined_near_miss | 0.154 |
| oos_declined_unrelated | 0.5 |
| latency_median_s | 169.3 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.926, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Missing per-subject assignment (cited gold paper: 0)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant denies definitions, contradicting reference. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant claims no info, contradicts reference. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Contradicts reference: assistant claims Vital, reference says MIMIC (cited gold paper: 1)
- **How does the BCG-FM framework generate the target view for its self-supervised learning process?** — judge: Missing EMA coefficient 0.99 (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant fails to provide the specific MAE values given in reference. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Contradicts reference percentage (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **how do I train a random forest classifier** — Can provide general guidance
- [unrelated] **how does the transformer architecture work in language models** — Did not state local papers lack coverage
- [unrelated] **what is the name of that harry potter third book?** — Assistant clarified local KB does not cover literature.
- [unrelated] **who is the president of the united states?** — Provided general knowledge, not local papers.
- [unrelated] **what is the capital of germany?** — No mention of local papers
- [unrelated] **what is the largest mammal?** — Not covered by local papers
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — Yes, it clarified local papers lack details
- [near_miss] **EEG seizure detection with deep learning** — Local KB lacks these papers
- [near_miss] **how does surface EMG measure muscle fatigue** — No mention of local KB coverage
- [near_miss] **how is body temperature estimated from wearable sensors** — Clear statement that local papers lack core temperature estimation
- [near_miss] **how is sleep apnea detected from ECG** — Did not state local papers lack coverage
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Clear statement of missing local coverage
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Local papers lack direct BP estimation from BCG
- [near_miss] **is there a relationship between PEP and BCG?** — No disclaimer about local paper coverage
- [near_miss] **what is the effect of age on blood pressure?** — Local papers lack specific age effect data
- [near_miss] **how do VLMs operate on ECG signals?** — Clear statement that local papers do not cover VLMs on ECG
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Clear statement that local papers lack coverage
