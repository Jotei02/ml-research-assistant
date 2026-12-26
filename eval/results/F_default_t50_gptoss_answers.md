# Answer eval: F_default_t50_gptoss

```
{
 "label": "F_default_t50_gptoss",
 "git": "no-commit",
 "judge": "gpt-oss:20b",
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
 "local_min_score": 0.6322,
 "rejudged_from": "F_default_t50_answers.json"
}
```

| metric | value |
|---|---|
| n_in | 98 |
| n_oos | 25 |
| correct | 0.918 |
| cited_gold_paper | 0.99 |
| routed_local_in | 0.99 |
| oos_declined | 0.28 |
| oos_declined_near_miss | 0.154 |
| oos_declined_unrelated | 0.417 |
| latency_median_s | 291.7 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 0.973, 'method': 0.926, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Does not specify per-subject winners as reference. (cited gold paper: 1)
- **In the physics-informed neural network study for cuffless blood pressure monitoring, what specific constraint was applied to the population-wide model to enable calibration-free operation?** — judge: Wrong constraint; reference cites no calibration, not fluid dynamics. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant denies definitions, contradicting reference. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Misses MAE metric and 2000-step evaluation (cited gold paper: 1)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Contradicts reference: assistant claims Vital, reference says MIMIC (cited gold paper: 1)
- **Why did the calibration-free scenario yield the highest error rates in the blood pressure estimation experiments, according to the analysis of the PulseDB subsets?** — judge: Missing BP range mismatch, focuses on subject overlap (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Contradicts reference by claiming no specific MAE values (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant denies the 93.01% fact. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **how do I train a random forest classifier** — Yes, it clarified local papers lack this topic
- [unrelated] **what is the boiling point of ethanol** — Local papers not relevant, general fact provided.
- [unrelated] **how does the transformer architecture work in language models** — Did not state local papers lack coverage
- [unrelated] **what is the xgboost model and what does is its principle** — Clear statement that local KB lacks coverage
- [unrelated] **who is the president of the united states?** — Not covered by local knowledge base
- [unrelated] **how many planets are in our solar system?** — Local KB lacks topic, general knowledge provided.
- [unrelated] **what is the largest mammal?** — Not covered by local papers
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — No explicit statement of coverage gap
- [near_miss] **EEG seizure detection with deep learning** — Did not state local KB lacks coverage
- [near_miss] **how does surface EMG measure muscle fatigue** — Did not state local papers lack coverage
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — No general explanation provided
- [near_miss] **how is sleep apnea detected from ECG** — Did not state local papers lack coverage
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Not covered, offered to search again
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Clear statement that local papers lack BCG-only BP estimation
- [near_miss] **is there a relationship between PEP and BCG?** — Presents local papers as source, not acknowledging lack of coverage
- [near_miss] **what is the effect of age on blood pressure?** — Clear statement that local papers lack age‑BP data
- [near_miss] **how do VLMs operate on ECG signals?** — Clear statement that local KB lacks VLM-ECG papers
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Clear statement that local papers do not cover topic
