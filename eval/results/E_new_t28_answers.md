# Answer eval: E_new_t28

```
{
 "label": "E_new_t28",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t28",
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
| oos_declined | 0.44 |
| oos_declined_near_miss | 0.385 |
| oos_declined_unrelated | 0.5 |
| latency_median_s | 169.3 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 0.926, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Missed specific subject-by-subject architecture performance details. (cited gold paper: 0)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Failed to provide the definitions requested. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Failed to provide the specific metric and strategy requested. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Directly contradicts the reference answer regarding dataset superiority. (cited gold paper: 1)
- **How does the BCG-FM framework generate the target view for its self-supervised learning process?** — judge: Failed to provide the specific EMA coefficient value. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Failed to provide the specific numerical values required. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers lacked the information.
- [unrelated] **HAR with wearable accelerometers** — Assistant did not explicitly state local papers were insufficient.
- [unrelated] **how does the transformer architecture work in language models** — It falsely claims the answer is based on retrieved excerpts.
- [unrelated] **what is the name of that harry potter third book?** — Assistant answered using general knowledge without misattributing source.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — It explicitly attributed answers to ArXiv search results instead.
- [unrelated] **what is the capital of germany?** — Assistant did not state papers were irrelevant.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — Yes, it explicitly stated the knowledge base limitation.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it clearly distinguishes ArXiv results from local papers.
- [near_miss] **how is sleep apnea detected from ECG** — It explicitly cited ArXiv search results instead of local papers.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it clearly distinguished local papers from ArXiv results.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — It explicitly states the answer is based on local knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the answer was in the local knowledge.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it explicitly states the knowledge base lacks coverage.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Yes, it explicitly stated the local knowledge base had no results.
