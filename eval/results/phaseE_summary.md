# Phase E: end to end (Kaggle 2×T4, 2026-12-23/24)

> **Correction (2026-12-26):** the "off-topic declined" rates below are withdrawn, and with them the claim that the 27B
> model "earns its size by knowing when not to answer": the judge's question was unclear. The 4B's 0.918 is also
> replaced by 0.939, because its saved answers included its private reasoning. See the [decision log](../../docs/decisions.md),
> entries 9 and 12.

Answer model qwen3.6:27b, judge gemma4:26b (lenient by ~4 points vs gpt-oss:20b; κ 0.88).
New default = hybrid search (dense + BM25, RRF) + bge-reranker-v2-m3, table-aware chunks, gate threshold calibrated per run (`--gate-from`, 0.632).
Old default = dense qwen3-embedding, no reranker (baseline_timed_r1, Kaggle; identical per-question verdicts to the local final_full run).

| Run | Questions | Correct | Cited gold paper | Off-topic declined |
| --- | --- | --- | --- | --- |
| Old default, 28 papers | 98 + 25 off-topic | 0.796 | 0.980 | 0.44 |
| **New default, 28 papers** | 98 + 25 | **0.929** | 0.969 | 0.44 |
| New default, 50 papers | 98 + 25 | 0.929 | 0.969 | 0.32 |
| New default, 50 papers, new-paper questions | 104 | 0.923 | 0.962 | — |
| New default, table questions | 20 | 0.450 | 1.000 | — |
| New default, numeric guard off | 98 + 25 | 0.949 | 0.980 | 0.44 |
| qwen3:4b answer model | 98 + 25 | 0.918 | — | 0.16 |
| Numeric guard off, repeat (records unverified numbers) | 98 + 25 | 0.959 | — | 0.44 |

Paired tests (`python -m eval.compare … --answers`):
- New vs old default: **+0.133 [+0.071, +0.204], 13 wins / 0 losses, p < 0.001.** Retrieval quality was the bottleneck: the same answer model goes from 80% to 93%.
- 28 → 50 papers: correctness identical (0/0 discordant). Declining off-topic questions went 0.44 → 0.32, but on 25 questions that is within noise (3 gained, 6 lost, p = 0.51; corrected 2026-12-25, an earlier version of this note read it as an effect). The best gate threshold does not drift (Phase D).
- New-paper questions (written on the 22 added papers, never used for tuning): 0.923, so the gain is not overfit to the original 98.
- Guard off vs on: +0.020, 2/0, p = 0.5 (not significant). In both changed questions the guard had fired and rewrote a correct answer into a wrong one; no question was fixed by it. It also adds ~47 s when it fires (16/123). Candidate for removal, pending a check that it isn't preventing invented numbers the judge doesn't penalise.
- Tables: retrieval finds the table (Hit@5 0.60) more often than the model answers from it (0.45). Reading markdown tables is the weak step.

Latency on Kaggle is not representative: 4 eval workers share one Ollama server, so query embedding waits behind generation (embed_query median 21 s). Measure latency separately with --workers 1.

## Follow-up run (kernel v7, 2026-12-24)

**Small answer model (qwen3:4b, the README quick-try model).** In-corpus correctness 0.918 vs 0.929 for qwen3.6:27b (1 win / 2 losses, p = 1.0): with strong retrieval, answering from the right excerpts is easy even for 4B. The cost is judgement: it declines only 16% of off-topic questions (27B: 44%); near-miss questions 8% vs 38%. 4B is fine for in-field questions on a laptop; the large model earns its size by knowing when not to answer.

**Latency, one question at a time** (30 in-corpus + 25 off-topic, 2×T4): median 61 s, p90 94 s. Answer generation is 83% of the time; query embedding 10% (6 s median, Ollama swapping models), local search 13%, guard rewrite 4% (fires on 8/55). Retrieval improvements cost almost nothing; speed is the answer model.

**What the numeric guard catches** (guard off, every answer's unverified numbers recorded): 16/123 answers contain numbers that are not in the retrieved text. Of those 46 numbers, 33 do appear elsewhere in the papers (real values the model read in a different excerpt or reformatted: false alarms), and 13 appear nowhere in the corpus, e.g. an off-topic "boiling point of ethanol" answer given from the model's own memory. Two guard-off runs score 0.949 and 0.959 vs 0.929 with the guard (3/0, p = 0.25): its rewrite breaks correct answers more often than it fixes them.
Proposal: keep the check, drop the rewrite. Flag unverified numbers in a note under the answer (the existing fallback path) instead of regenerating the answer.

**Correction (2026-12-25):** part of the 33 "false alarms" had a simpler cause. The PDF parser writes some decimals as `0 _._ 786`, so numbers present in the retrieved excerpt did not match. Fixed in `agent.agent._plain_numbers`; the counts above predate the fix.

**Decision (2026-12-24, user):** guard default is now `note`: the answer is kept and unverified numbers are listed under it; no rewrite. `NUMERIC_GUARD=rewrite` keeps the old behaviour for comparison, `0` turns the check off. Tests: eval/test_guard.py. The guard-off runs above approximate the new default's correctness (the note adds text but does not change the answer); not yet re-run end to end with the note.
