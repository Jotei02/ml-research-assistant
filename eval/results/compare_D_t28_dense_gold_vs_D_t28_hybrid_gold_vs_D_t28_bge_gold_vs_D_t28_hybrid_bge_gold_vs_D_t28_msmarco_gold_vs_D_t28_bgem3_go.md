# Paired comparison vs `D_t28_dense_gold` (98 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| D_t28_dense_gold | Hit@5 | 0.735 | — | — | — | — |
| D_t28_hybrid_gold | Hit@5 | 0.806 | +0.071 | [-0.010, +0.153] | 13/6 | 0.167 |
| D_t28_bge_gold | Hit@5 | 0.827 | +0.092 * | [+0.020, +0.163] | 12/3 | 0.035 |
| D_t28_hybrid_bge_gold | Hit@5 | 0.888 | +0.153 * | [+0.061, +0.245] | 19/4 | 0.003 |
| D_t28_msmarco_gold | Hit@5 | 0.684 | -0.051 | [-0.143, +0.031] | 7/12 | 0.359 |
| D_t28_bgem3_gold | Hit@5 | 0.643 | -0.092 | [-0.184, +0.000] | 6/15 | 0.078 |
| D_t28_nocap_gold | Hit@5 | 0.735 | +0.000 | [+0.000, +0.000] | 0/0 | 1.000 |
| D_c28_dense_gold | Hit@5 | 0.714 | -0.020 | [-0.061, +0.020] | 1/3 | 0.625 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
