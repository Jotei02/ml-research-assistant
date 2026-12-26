# Answer eval: F_default_t50

```
{
 "label": "F_default_t50",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "think": "0",
 "numeric_guard": "note",
 "embed": "ollama",
 "embed_model": "qwen3-embedding",
 "chroma_dir": "data/chroma_t50",
 "search": "hybrid",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "top_k": 8,
 "max_per_section": 2,
 "gate": "score",
 "local_min_score": 0.6322
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.939 |
| cited_gold_paper | 0.99 |
| routed_local_in | 0.99 |
| oos_declined | 0.36 |
| oos_declined_near_miss | 0.154 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 291.7 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.963, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Missed specific subject-by-subject architecture performance mapping. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required definitions. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Assistant failed to find the specific metric and strategy. (cited gold paper: 1)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset superiority. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Assistant failed to find the specific values provided. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find the specific value provided. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers do not cover it.
- [unrelated] **how does the transformer architecture work in language models** — It falsely claims the answer is based on retrieved excerpts.
- [unrelated] **what is the xgboost model and what does is its principle** — Yes, it clearly distinguishes local vs. general knowledge.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not state papers do not cover it.
- [unrelated] **what is the capital of germany?** — Assistant did not state papers were irrelevant.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — Clearly distinguished local knowledge from missing technical details.
- [near_miss] **EEG seizure detection with deep learning** — Assistant failed to state local papers did not cover it.
- [near_miss] **how is body temperature estimated from wearable sensors** — It failed to address the question or the knowledge base.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Yes, it explicitly distinguished local papers from ArXiv.
- [near_miss] **how is sleep apnea detected from ECG** — It failed to state local papers do not cover it.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the papers do not contain it.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Clearly distinguished local findings from potential external searches.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the answer was in the local knowledge.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it clearly distinguished local papers from the answer.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it explicitly distinguishes ArXiv results from local knowledge.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Yes, it clearly distinguished local vs. ArXiv results.
