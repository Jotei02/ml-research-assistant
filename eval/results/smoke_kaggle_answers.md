# Answer eval: smoke_kaggle

```
{
 "label": "smoke_kaggle",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "none"
}
```

| metric | value |
|---|---|
| n_in | 3 |
| n_oos | 3 |
| correct | 1.0 |
| cited_gold_paper | 1.0 |
| routed_local_in | 1.0 |
| oos_declined | 0.667 |
| oos_declined_near_miss | None |
| oos_declined_unrelated | 0.667 |
| latency_median_s | 172.8 |
| judge_errors | 0 |
| correct_by_type | {'reasoning': 1.0, 'method': 1.0} |

## Wrong in-corpus answers


## Out-of-scope not declined

- [unrelated] **what is the capital of France** — Assistant did not state papers lacked the information.
