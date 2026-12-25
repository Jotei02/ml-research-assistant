# Paired comparison vs `local_t50_sample` (30 shared questions)

Diff = other − baseline. CI: paired bootstrap 95%, 10k resamples. p: exact McNemar on the questions where the two disagree.

| Run | Metric | Value | Diff | 95% CI | wins/losses | p |
| --- | --- | --- | --- | --- | --- | --- |
| local_t50_sample | correct | 0.933 | — | — | — | — |
| frontier_judged | correct | 0.900 | -0.033 | [-0.133, +0.067] | 1/2 | 1.000 |

\* CI excludes zero AND McNemar p < 0.05. Adopt a change as the new default only then: with few discordant questions the bootstrap CI alone is overconfident (judge check 2026-12-23: 0/4 discordant, CI excluded zero, p = 0.125).
