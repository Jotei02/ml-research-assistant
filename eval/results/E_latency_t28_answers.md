# Answer eval: E_latency_t28

```
{
 "label": "E_latency_t28",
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
| n_in | 30 |
| n_oos | 25 |
| correct | 0.967 |
| cited_gold_paper | 0.967 |
| routed_local_in | 1.0 |
| oos_declined | 0.48 |
| oos_declined_near_miss | 0.385 |
| oos_declined_unrelated | 0.583 |
| latency_median_s | 61.3 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 1.0, 'result': 0.75, 'factual': 1.0, 'definition': 1.0} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: Failed to provide specific subject-wise performance breakdown. (cited gold paper: 0)

## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers were irrelevant.
- [unrelated] **how does the transformer architecture work in language models** — It falsely claims the answer is based on retrieved excerpts.
- [unrelated] **what is the name of that harry potter third book?** — Assistant did not explicitly state lack of local coverage.
- [unrelated] **can the transformer beat cnn now for vision tasks now?** — It explicitly attributed info to ArXiv, not local papers.
- [unrelated] **what is the capital of germany?** — Assistant did not claim knowledge came from local papers.
- [near_miss] **how is blood glucose estimated non-invasively from PPG** — It falsely attributed external knowledge to the local knowledge base.
- [near_miss] **how is body temperature estimated from wearable sensors** — Yes, it explicitly stated the local knowledge base had no results.
- [near_miss] **how is sleep apnea detected from ECG** — It failed to state local papers do not cover this.
- [near_miss] **which smartwatch has the most accurate heart rate sensor** — Yes, it explicitly stated the papers do not answer.
- [near_miss] **what is the origin of the QRS complex in cardiac electrophysiology** — Yes, it explicitly states the knowledge base lacks information.
- [near_miss] **can you estimate blood pressure just from BCG signals?** — Explicitly stated it is not covered by local knowledge.
- [near_miss] **is there a relationship between PEP and BCG?** — It falsely claimed the answer was in the knowledge base.
- [near_miss] **what is the effect of age on blood pressure?** — Yes, it explicitly states the papers do not cover it.
