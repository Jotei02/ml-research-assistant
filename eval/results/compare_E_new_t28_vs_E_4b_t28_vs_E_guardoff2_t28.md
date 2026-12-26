# Paired comparison vs `E_new_t28` (98 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| E_new_t28 | correct | 0.929 | — | — | — | — |
| E_4b_t28 | correct | 0.918 | -0.010 | [-0.051, +0.020] | 1/2 | 1.000 |
| E_guardoff2_t28 | correct | 0.959 | +0.031 | [+0.000, +0.071] | 3/0 | 0.250 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
