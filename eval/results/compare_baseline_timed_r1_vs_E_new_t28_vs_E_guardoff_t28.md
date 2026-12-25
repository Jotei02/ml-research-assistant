# Paired comparison vs `baseline_timed_r1` (98 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| baseline_timed_r1 | correct | 0.796 | — | — | — | — |
| E_new_t28 | correct | 0.929 | +0.133 * | [+0.071, +0.204] | 13/0 | 0.000 |
| E_guardoff_t28 | correct | 0.949 | +0.153 * | [+0.082, +0.225] | 15/0 | 0.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
