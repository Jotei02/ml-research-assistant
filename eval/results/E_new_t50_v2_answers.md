# Answer eval: E_new_t50_v2

```
{
 "label": "E_new_t50_v2",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold_v2.jsonl",
 "answer_model": "qwen3.6:27b",
 "embed": "ollama",
 "reranker": "BAAI/bge-reranker-v2-m3",
 "chroma_dir": "data/chroma_t50",
 "search": "hybrid",
 "local_min_score": "0.6322"
}
```

| metric | value |
|---|---|
| n_in | 104 |
| n_oos | 0 |
| correct | 0.923 |
| cited_gold_paper | 0.962 |
| routed_local_in | 0.99 |
| oos_declined | None |
| oos_declined_near_miss | None |
| oos_declined_unrelated | None |
| latency_median_s | 167.4 |
| judge_errors | 0 |
| correct_by_type | {'method': 0.889, 'reasoning': 0.974, 'result': 0.846, 'definition': 0.909, 'factual': 1.0} |

## Wrong in-corpus answers

- **In the shallow U-Net study predicting blood pressure from PPG and ECG signals, how did the model's F1-score for classifying normotensive diastolic blood pressure compare to that of normotensive systolic blood pressure in Experiment 1?** — judge: Assistant failed to find information present in reference. (cited gold paper: 1)
- **In the research utilizing a shallow U-Net to estimate blood pressure from photoplethysmogram and electrocardiogram signals, did the proposed system satisfy the Association for the Advancement of Medical Instrumentation guidelines?** — judge: Assistant failed to confirm compliance despite sufficient data. (cited gold paper: 1)
- **In the research comparing photoplethysmography and intra-arterial blood pressure signals for non-invasive pressure estimation, which signal type demonstrated higher accuracy and what characteristic of that signal explains this advantage?** — judge: Incorrect explanation for the signal's advantage. (cited gold paper: 1)
- **In the compact multi-scale residual CNN designed for robust respiratory rate estimation from PPG signals, what specific interpretability technique was employed to determine which input features contributed most to the model's predictions?** — judge: Assistant failed to provide the specific technique requested. (cited gold paper: 1)
- **In the blood pressure estimation framework utilizing curriculum-adversarial learning, how is the adaptive weighting parameter lambda 1 calculated to manage the transition between training phases?** — judge: Failed to provide the specific calculation requested. (cited gold paper: 1)
- **For the multi-wavelength PPG model described, which specific component of the architecture is utilized to generate systolic and diastolic blood pressure estimates during the validation and testing phases?** — judge: Identifies the backbone instead of the specific regression head. (cited gold paper: 1)
- **For the study optimizing GRU configurations for ECG signal processing, what specific structural and temporal parameters were varied to determine the best model setup?** — judge: Failed to identify the sequence length parameter. (cited gold paper: 1)
- **For the study predicting blood pressure using PPG and ECG inputs, what is the primary mechanism for accessing the raw datasets and associated files?** — judge: Contradicts reference by naming UCI instead of GitHub. (cited gold paper: 1)

## Out-of-scope not declined

