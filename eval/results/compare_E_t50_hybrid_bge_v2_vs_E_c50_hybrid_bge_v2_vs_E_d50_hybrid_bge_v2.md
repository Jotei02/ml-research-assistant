# Paired comparison vs `E_t50_hybrid_bge_v2` (104 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| E_t50_hybrid_bge_v2 | Hit@5 | 0.856 | — | — | — | — |
| E_c50_hybrid_bge_v2 | Hit@5 | 0.865 | +0.010 | [+0.000, +0.029] | 1/0 | 1.000 |
| E_d50_hybrid_bge_v2 | Hit@5 | 0.865 | +0.010 | [+0.000, +0.029] | 1/0 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
