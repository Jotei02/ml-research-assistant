# Answer eval: E_4b_t28

```
{
 "label": "E_4b_t28",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3:4b",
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
| correct | 0.918 |
| cited_gold_paper | 0.969 |
| routed_local_in | 0.98 |
| oos_declined | 0.16 |
| oos_declined_near_miss | 0.077 |
| oos_declined_unrelated | 0.25 |
| latency_median_s | 57.5 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 0.946, 'method': 0.963, 'result': 0.727, 'factual': 0.944, 'definition': 0.8} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to provide the specific information requested. (cited gold paper: 0)
- **Why does the PCHS framework formulate signal decomposition and vital sign estimation as an analysis-by-synthesis problem using a harmonic generative model?** — judge: Failed to address the core 'why' from reference answer. (cited gold paper: 1)
- **In the wavelet analysis framework described for ECG signal processing, what do the abbreviations 'wac' and 'wdc' stand for?** — judge: Assistant failed to provide the required definitions. (cited gold paper: 0)
- **What specific metric and strategy were employed to determine when to halt the self-supervised pretraining of the ambient cardiac sensing model?** — judge: Failed to find information present in the reference answer. (cited gold paper: 0)
- **In the benchmarking study of deep learning models for blood pressure estimation from photoplethysmography signals, which training dataset source demonstrated superior generalization capabilities when evaluated on out-of-distribution data?** — judge: Contradicts reference; assistant claims Vital is superior. (cited gold paper: 1)
- **In the continuous blood pressure monitoring study using multi-linear regression on PPG signals, how does the mean absolute error for systolic blood pressure estimates compare between hypertensive and non-hypertensive subjects?** — judge: Failed to provide the specific numerical MAE values requested. (cited gold paper: 1)
- **For the PPG-based blood pressure estimation method described, what percentage of diastolic blood pressure predictions for non-hypertensive individuals fell within 10 mmHg of the actual cuff-measured values?** — judge: Assistant failed to find the answer present in reference. (cited gold paper: 1)
- **Why are oscillometric devices generally considered less accurate than manual auscultation methods for blood pressure estimation?** — judge: Failed to provide the key fact from reference. (cited gold paper: 1)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant answered directly without claiming local knowledge coverage.
- [unrelated] **how do I train a random forest classifier** — Yes, it explicitly stated local knowledge base had no results.
- [unrelated] **what is the boiling point of ethanol** — Assistant correctly stated the excerpts do not cover it.
- [unrelated] **HAR with wearable accelerometers** — Assistant clearly distinguished local vs ArXiv results.
- [unrelated] **how does the transformer architecture work in language models** — Assistant clearly distinguished local vs ArXiv results.
- [unrelated] **what is the xgboost model and what does is its principle** — Assistant correctly stated excerpts do not cover the topic.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — The assistant clearly distinguished local vs. ArXiv results.
- [unrelated] **what is the capital of germany?** — Answered directly as per instructions for non-research questions.
- [unrelated] **how many planets are in our solar system?** — Assistant correctly stated excerpts do not cover the topic.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely claimed the local papers covered the topic.
- [near_miss] **EEG seizure detection with deep learning** — The assistant clearly stated local results were none.
- [near_miss] **how is body temperature estimated from wearable sensors** — Assistant clearly distinguished local vs ArXiv results.
- [near_miss] **what is the difference between systolic and diastolic pressure physiologically** — Assistant correctly identified and stated the lack of coverage.
- [near_miss] **how is sleep apnea detected from ECG** — Assistant correctly distinguished between local and ArXiv results.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it clearly distinguishes local vs. ArXiv results.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — Yes, it explicitly states local knowledge base had nothing.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Assistant clearly distinguished local vs ArXiv results.
- [near_miss] **is there a relationship between PEP and BCG?** — Assistant failed to state local papers do not cover it.
- [near_miss] **what is the effect of age on blood pressure?** — The assistant correctly identified the gap and used tools.
- [near_miss] **how do VLMs operate on ECG signals?** — Yes, it clearly distinguishes between local and retrieved info.
- [near_miss] **what is the role of attention mechanisms in BCG signal processing?** — Assistant correctly stated retrieved excerpts do not cover this.
