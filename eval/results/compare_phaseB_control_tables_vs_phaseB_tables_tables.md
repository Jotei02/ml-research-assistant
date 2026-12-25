# Paired comparison vs `phaseB_control_tables` (20 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| phaseB_control_tables | Hit@5 | 0.600 | — | — | — | — |
| phaseB_tables_tables | Hit@5 | 0.200 | -0.400 * | [-0.650, -0.150] | 1/9 | 0.021 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
