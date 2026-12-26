# Phase F: final checks (2026-12-25)

All runs: 50 papers, hybrid search, bge-reranker-v2-m3, gate 0.6322, qwen3.6:27b, judge gemma4:26b.

> **Correction (2026-12-26):** the "off-topic declined" rates are withdrawn ([decision log](../../docs/decisions.md), entry 12).

## Shipped default (`F_default_t50`) vs `E_new_t50`
The only intended change is the number check: flag instead of rewrite.

| Metric | E_new_t50 | F_default_t50 | Paired |
| --- | --- | --- | --- |
| Correct (98) | 0.929 | 0.939 | +0.010 [0.000, +0.031], 1/0, p = 1.0 |
| Off-topic declined (25) | 0.32 (8) | 0.36 (9) | 2/1 |

Numbers flagged in 9 of 123 answers (15 numbers): 7 answerable, of which 5 judged correct, and 2 off-topic.
The gate test passed on Kaggle: 8 passed, 2 expected failures (known near misses).
Latency in these runs is not usable: 4 questions ran at once. See `E_latency_t28` for one at a time.

## Follow-ups (`followups.json`, 16 conversations)
Right paper cited: 16/16 with rewriting, 7/16 without (9/0, p = 0.004).

## Thinking on (`F_think_t50`, first 20 questions)
19/20 with thinking, 19/20 without, same verdict on every question.

## Claude Code (`frontier_judged`) vs local (`local_t50_sample`)
claude-opus-5-6, CLI 2.1.358, WebSearch and WebFetch only, one run per question.

| Questions | Local | Claude Code | Paired |
| --- | --- | --- | --- |
| All 30 | 28 | 27 | -0.033 [-0.133, +0.067], 1/2, p = 1.0 |
| Without the contaminated one (29) | 27 | 27 | 0.000 [-0.103, +0.103], 1/1, p = 1.0 |

The left-out question asks about the processing steps in an ECG/BCG heart rate variability comparison. The CLI
exposes the account's email to the model, and that answer used it to choose a paper. The exclusion was decided after
scoring, so both rows are reported.
