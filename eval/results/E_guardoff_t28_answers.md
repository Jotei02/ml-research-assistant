# Answer eval: E_guardoff_t28

```
{
 "label": "E_guardoff_t28",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t28",
 "search": "hybrid",
 "numeric_guard": "0",
 "local_min_score": "0.6322"
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.949 |
| cited_gold_paper | 0.98 |
| routed_local_in | 0.98 |
| oos_declined | 0.44 |
| oos_declined_near_miss | 0.231 |
| oos_declined_unrelated | 0.667 |
| latency_median_s | 154.5 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.963, 'result': 0.818, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required information. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Failed to provide the specific metric and strategy requested. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset superiority. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant failed to provide the specific numerical values required. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find the specific value provided. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — Clearly distinguished local knowledge from ArXiv and general context.
- [unrelated] **what is the name of that harry potter third book?** — Assistant answered using general knowledge without claiming local source.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely claims the answer is based on local knowledge.
- [near_miss] **EEG seizure detection with deep learning** — Yes, it explicitly stated papers are not in knowledge base.
- [near_miss] **how does surface EMG measure muscle fatigue** — Yes, it explicitly stated papers are not in knowledge base.
- [near_miss] **how is sleep apnea detected from ECG** — Yes, it explicitly stated papers are not in local KB.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it clearly distinguishes ArXiv results from local papers.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — Yes, it explicitly states the papers do not cover it.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Yes, it explicitly states the answer is based on local knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the answer was in the local knowledge.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly states the local papers do not cover it.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Explicitly stated local knowledge base did not contain information.
