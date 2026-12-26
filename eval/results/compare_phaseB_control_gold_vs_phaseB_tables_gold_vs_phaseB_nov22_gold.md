# Paired comparison vs `phaseB_control_gold` (98 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| phaseB_control_gold | Hit@5 | 0.714 | — | — | — | — |
| phaseB_tables_gold | Hit@5 | 0.735 | +0.020 | [-0.020, +0.061] | 3/1 | 0.625 |
| phaseB_nov22_gold | Hit@5 | 0.714 | +0.000 | [+0.000, +0.000] | 0/0 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
