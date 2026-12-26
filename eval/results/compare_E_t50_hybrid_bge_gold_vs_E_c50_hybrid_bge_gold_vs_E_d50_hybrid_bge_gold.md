# Paired comparison vs `E_t50_hybrid_bge_gold` (98 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| E_t50_hybrid_bge_gold | Hit@5 | 0.878 | — | — | — | — |
| E_c50_hybrid_bge_gold | Hit@5 | 0.867 | -0.010 | [-0.051, +0.031] | 2/3 | 1.000 |
| E_d50_hybrid_bge_gold | Hit@5 | 0.878 | +0.000 | [-0.051, +0.051] | 3/3 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
