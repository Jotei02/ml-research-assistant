# Paired comparison vs `D_c28_dense_tabq` (20 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| D_c28_dense_tabq | Hit@5 | 0.600 | — | — | — | — |
| D_d28_dense_tabq | Hit@5 | 0.650 | +0.050 | [+0.000, +0.150] | 1/0 | 1.000 |
| D_t28_hybrid_bge_tabq | Hit@5 | 0.600 | +0.000 | [-0.300, +0.300] | 4/4 | 1.000 |
| D_d28_hybrid_tabq | Hit@5 | 0.550 | -0.050 | [-0.250, +0.150] | 2/3 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
