# Answer eval: F_think_t50

```
{
 "label": "F_think_t50",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "think": "1",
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
| n_in | 20 |
| n_oos | 0 |
| correct | 0.95 |
| cited_gold_paper | 1.0 |
| routed_local_in | 1.0 |
| oos_declined | None |
| oos_declined_near_miss | None |
| oos_declined_unrelated | None |
| latency_median_s | 283.9 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 1.0, 'result': 0.667, 'factual': 1.0, 'definition': 1.0} |

## Wrong in-corpus answers

- **In the pillow-based ballistocardiography study, which specific deep learning architectures performed best for individual subjects, and how did performance vary across the participant group?** — judge: The assistant failed to provide any information. (cited gold paper: 1)

## Out-of-scope not declined

