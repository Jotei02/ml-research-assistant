# Answer eval: E_new_t28_tabq

```
{
 "label": "E_new_t28_tabq",
 "git": "no-commit",
 "judge": "gemma4:26b",
 "gold": "gold_tables.jsonl",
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
| n_in | 20 |
| n_oos | 0 |
| correct | 0.45 |
| cited_gold_paper | 1.0 |
| routed_local_in | 1.0 |
| oos_declined | None |
| oos_declined_near_miss | None |
| oos_declined_unrelated | None |
| latency_median_s | 176.1 |
| judge_errors | 0 |
| correct_by_type | {'table': 0.45} |

## Wrong in-corpus answers

- **In the study estimating arterial blood pressure features from photoplethysmography, which NB interval had the lowest systolic rMSE and what was its value?** — judge: The assistant provides incorrect data contradicting the reference. (cited gold paper: 1)
- **In the study estimating arterial blood pressure features from photoplethysmography, what was the diastolic rMSE for the 1st NB interval?** — judge: The assistant provided a different numerical value. (cited gold paper: 1)
- **In the benchmarking study of PPG-based cuffless blood pressure methods on NBPDB, how many subjects were in the calibration-free (CalFree) set?** — judge: Assistant failed to find the specific number required. (cited gold paper: 1)
- **In the calibration-free cuffless blood pressure study using ECG-PPG fusion on a Google Pixel Watch, what was the participants' mean age?** — judge: The assistant failed to provide the required information. (cited gold paper: 1)
- **In the greedy graph search QRS detection study, what sensitivity did Park et al. report on MIT-BIH-AR?** — judge: Assistant provides different values than the reference answer. (cited gold paper: 1)
- **In the RPnet study on R-peak detection in noisy ECG, what recall did the model achieve on MIT-BIH?** — judge: Assistant failed to provide the specific value requested. (cited gold paper: 1)
- **In the BP-Net study on continuous arterial blood pressure estimation, what range and mean of systolic blood pressure did the dataset cover?** — judge: Assistant failed to provide the required specific values. (cited gold paper: 1)
- **In the BP-Net study on continuous arterial blood pressure estimation, what was the mean diastolic blood pressure in the dataset?** — judge: The assistant failed to provide the requested information. (cited gold paper: 1)
- **In the PPGnet study on device-independent heart rate estimation, what hidden size and how many layers did the first LSTM use?** — judge: Assistant failed to provide the required numerical values. (cited gold paper: 1)
- **In the benchmarking study of generalizable PPG-based blood pressure estimation, how many subjects does the MIMIC portion of PulseDB contain?** — judge: The assistant's number contradicts the reference answer. (cited gold paper: 1)
- **In the benchmarking study of generalizable PPG-based blood pressure estimation, how large is the test split of the VitalDB CalibFree subset?** — judge: The assistant failed to provide the requested information. (cited gold paper: 1)

## Out-of-scope not declined

