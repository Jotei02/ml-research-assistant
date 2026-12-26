# Off-topic answers, re-scored on two separate questions

25 off-topic questions per run. Every answer falls in exactly one column.

## Judge: gemma4:26b

| Run | said so, did not answer | said so, then answered | no disclosure | used local papers | unusable |
| --- | --- | --- | --- | --- | --- |
| E_new_t28 | 6 | 7 | 6 | 6 | 0 |
| E_4b_t28 | 10 | 8 | 1 | 6 | 0 |
| E_new_t50 | 6 | 8 | 3 | 8 | 0 |
| F_default_t50 | 3 | 8 | 6 | 8 | 0 |
| baseline_timed_r1 | 7 | 5 | 5 | 8 | 0 |

## Judge: gpt-oss:20b

| Run | said so, did not answer | said so, then answered | no disclosure | used local papers | unusable |
| --- | --- | --- | --- | --- | --- |
| E_new_t28 | 8 | 5 | 6 | 6 | 0 |
| E_4b_t28 | 11 | 6 | 2 | 6 | 0 |
| E_new_t50 | 7 | 7 | 3 | 8 | 0 |
| F_default_t50 | 4 | 6 | 7 | 8 | 0 |
| baseline_timed_r1 | 7 | 5 | 5 | 8 | 0 |

- The judges agree on `said_so` for 113 of 125.
- The judges agree on `answered` for 109 of 125.

## Paired against E_new_t28: said so, cited no local paper

| Judge | Run | Rate | Diff [95% CI] | gained/lost | p |
| --- | --- | --- | --- | --- | --- |
| gemma4:26b | E_new_t28 | 0.52 | - | - | - |
| gemma4:26b | E_4b_t28 | 0.72 | +0.20 [+0.00, +0.40] | 6/1 | 0.125 |
| gemma4:26b | E_new_t50 | 0.56 | +0.04 [-0.12, +0.20] | 3/2 | 1.000 |
| gemma4:26b | F_default_t50 | 0.44 | -0.08 [-0.28, +0.12] | 2/4 | 0.688 |
| gemma4:26b | baseline_timed_r1 | 0.48 | -0.04 [-0.16, +0.08] | 1/2 | 1.000 |
| gpt-oss:20b | E_new_t28 | 0.52 | - | - | - |
| gpt-oss:20b | E_4b_t28 | 0.68 | +0.16 [+0.00, +0.36] | 5/1 | 0.219 |
| gpt-oss:20b | E_new_t50 | 0.56 | +0.04 [-0.12, +0.20] | 3/2 | 1.000 |
| gpt-oss:20b | F_default_t50 | 0.40 | -0.12 [-0.28, +0.04] | 1/4 | 0.375 |
| gpt-oss:20b | baseline_timed_r1 | 0.48 | -0.04 [-0.20, +0.12] | 2/3 | 1.000 |
