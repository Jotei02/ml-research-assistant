# Paired comparison vs `D_t50_dense_v2` (104 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| D_t50_dense_v2 | Hit@5 | 0.702 | — | — | — | — |
| D_t50_hybrid_v2 | Hit@5 | 0.721 | +0.019 | [-0.067, +0.106] | 11/9 | 0.824 |
| D_t50_bge_v2 | Hit@5 | 0.817 | +0.115 * | [+0.038, +0.202] | 16/4 | 0.012 |
| D_t50_hybrid_bge_v2 | Hit@5 | 0.856 | +0.154 * | [+0.067, +0.240] | 20/4 | 0.002 |
| D_t50_msmarco_v2 | Hit@5 | 0.606 | -0.096 | [-0.192, +0.000] | 9/19 | 0.087 |
| D_t50_bgem3_v2 | Hit@5 | 0.615 | -0.086 | [-0.173, +0.000] | 7/16 | 0.093 |
| D_t50_nocap_v2 | Hit@5 | 0.702 | +0.000 | [+0.000, +0.000] | 0/0 | 1.000 |
| D_c50_dense_v2 | Hit@5 | 0.702 | +0.000 | [-0.038, +0.038] | 2/2 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
