# Paired comparison vs `E_t28_hybrid_bge_tabq` (20 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| E_t28_hybrid_bge_tabq | Hit@5 | 0.600 | — | — | — | — |
| E_c28_hybrid_bge_tabq | Hit@5 | 0.750 | +0.150 | [-0.100, +0.400] | 5/2 | 0.453 |
| E_d28_hybrid_bge_tabq | Hit@5 | 0.800 | +0.200 | [+0.050, +0.400] | 4/0 | 0.125 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
