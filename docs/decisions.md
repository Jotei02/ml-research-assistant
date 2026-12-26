# Decision log

What was decided in this project, why, and what it cost. Oldest first. Each entry links to its evidence. An entry is not
rewritten when it turns out wrong: a later one replaces it and says so.

Entries 1 to 13 were first written on 2026-12-26 from the saved reports and commits.

**The rule for changing a default, since 2026-12-23:** a paired test on the same questions, where the 95% interval excludes zero *and* the exact
McNemar p is below 0.05. Exceptions are named in their entry.

| # | Decision | Status |
| --- | --- | --- |
| 1 | [Embed with qwen3-embedding](#1-embed-with-qwen3-embedding) | Decided |
| 2 | [No reranker](#2-no-reranker) | **Replaced by 6** |
| 3 | [Decide in code when the local papers cover a question](#3-decide-in-code-when-the-local-papers-cover-a-question) | Decided; threshold updated |
| 4 | [Do not chase accuracy with a bolder answerer](#4-do-not-chase-accuracy-with-a-bolder-answerer) | Decided; evidence weakened by 12 |
| 5 | [Give each table its own chunk](#5-give-each-table-its-own-chunk) | **Open again** |
| 6 | [Keyword search plus a strong reranker](#6-keyword-search-plus-a-strong-reranker) | Decided; confirmed by a second judge |
| 7 | [Remove the section cap](#7-remove-the-section-cap) | Agreed, not done yet |
| 8 | [Flag numbers, do not rewrite them](#8-flag-numbers-do-not-rewrite-them) | Decided |
| 9 | [Keep the 27B model as default, offer 4B](#9-keep-the-27b-model-as-default-offer-4b) | Provisional: 4B matches it so far |
| 10 | [Rewrite follow-up questions before searching](#10-rewrite-follow-up-questions-before-searching) | Decided |
| 11 | [Leave thinking mode off](#11-leave-thinking-mode-off) | Decided |
| 12 | [Replace the off-topic score](#12-replace-the-off-topic-score) | Decided |
| 13 | [Two LLM judges, no human check](#13-two-llm-judges-no-human-check) | Decided; confirmed by a second judge |
| 14 | [Say in code when the papers don't cover a question](#14-say-in-code-when-the-papers-dont-cover-a-question) | Decided |

## 1. Embed with qwen3-embedding
*Before 2026-12-08*
- **Options:** Hit@5 on 98 questions: MiniLM 0.490, qwen3-embedding **0.714** (+0.225 [+0.112, +0.337], p < 0.001). bge-m3 was
  tried later: 0.643 against 0.735 for qwen3-embedding on the newer index (p = 0.08).
- **Cost:** about 10% of answer time, mostly the model server switching between models.
- **Evidence:** [MiniLM](../eval/results/compare_minilm_vs_qwen3emb_dense.md), [bge-m3 and others](../eval/results/phaseD_summary.md)

## 2. No reranker
*Before 2026-12-08. Replaced by entry 6 on 2026-12-24.*
- **Found:** a small reranker (ms-marco MiniLM) lowered Hit@5 from 0.714 to 0.633.
- **Decision then:** turn reranking off.
- **What was wrong:** one small model was tested and the conclusion was about rerankers in general.

## 3. Decide in code when the local papers cover a question
*Before 2026-12-08; threshold updated 2026-12-24*
- **Decision:** always search the local papers first, and use them only if the best score passes a threshold. The model never
  gets to skip the search.
- **Options:** asking the LLM whether the excerpts were enough blocked near misses best, but also rejected 45% of
  answerable questions.
- **Result:** with 50 papers, at 0.632 it keeps 96 of 98 answerable questions and blocks 17 of 25 off-topic ones. The best threshold was the same at 28 and 50
  papers.
- **Limits:** relevant is not the same as answerable, so near misses still get through. The threshold was chosen on the
  questions it is scored on.
- **Evidence:** [first comparison](earlier-results.md), [28 papers](../eval/results/E_routing_t28_routing.md), [50 papers](../eval/results/E_routing_t50_routing.md)

## 4. Do not chase accuracy with a bolder answerer
*Before 2026-12-08*
- **Options:** another 27B model (qwen3.8), and a prompt rule asking for specific values. On 40 questions they gained 1 and 2 correct
  answers, and declined fewer off-topic questions (0.44 and 0.32, against 0.56).
- **Decision:** reject both.
- **Limit:** differences this small are within noise, and entry 12 later found the declining score itself unreliable. Not retested with
  the current search.
- **Evidence:** [first results](earlier-results.md)

## 5. Give each table its own chunk
*2026-12-23. Open again since 2026-12-26.*
- **Problem:** tables were mixed into the surrounding text.
- **Decision then:** give each table its own chunk. It made no significant difference on the main questions, and why it
  became the default was not written down.
- **Options:** Hit@5 with the current search, on 20 table questions:

| How tables are indexed | 28 papers | 50 papers |
| --- | --- | --- |
| Own chunk (current default) | 0.60 | 0.60 |
| Left in the text | 0.75 | 0.65 |
| **Both** | **0.80** | **0.70** |

- **Found:** with embedding search alone, own chunks were clearly worse (0.60 → 0.20, p = 0.02), because a table is mostly
  numbers and says little about its topic. The current search recovers that loss, which hid the question of whether own
  chunks are worth having.
- **Now:** indexing tables both ways is never worse on a table question (4 gained, none lost at 28 papers; 2 and 0 at 50),
  and changes the other question sets by 0.02 or less. **Not significant** (p = 0.125 and 0.5): 20 questions are too few.
- **Next:** test it on more table questions before changing the default.
- **Related weakness:** only 45% of table questions are answered correctly, so finding the table is not the whole problem.
- **Evidence:** [embedding search](../eval/results/compare_phaseB_control_tables_vs_phaseB_tables_tables.md),
  [28 papers](../eval/results/compare_E_t28_hybrid_bge_tabq_vs_E_c28_hybrid_bge_tabq_vs_E_d28_hybrid_bge_tabq.md),
  [50 papers](../eval/results/compare_E_t50_hybrid_bge_tabq_vs_E_c50_hybrid_bge_tabq_vs_E_d50_hybrid_bge_tabq.md)
  (`t` = own chunk, `c` = in the text, `d` = both)

## 6. Keyword search plus a strong reranker
*2026-12-24. Replaces entry 2.*
- **Options:** Hit@5 on the original 98 questions, then on 104 questions about papers added later:

| Search | Original | New papers |
| --- | --- | --- |
| Embeddings only | 0.735 | 0.702 |
| + small reranker | 0.684 | 0.606 |
| + keyword search | 0.806 | 0.721 |
| + strong reranker (bge-reranker-v2-m3) | 0.827 | 0.817 |
| **+ both** | **0.888** | **0.856** |

- **Result:** correct answers rose from 80% to 93% (+13 points [+7, +20], 13 gained, none lost) with the same answer model.
  This also overturned an earlier conclusion that the answer model was the bottleneck. A second judge agrees (entry 13).
- **Limit:** keyword search is not significant on its own (p = 0.17). It is kept because the combination is the best.
- **Cost:** needs a GPU to be quick; about 13 s per question on a laptop CPU. The keyword index is in memory and would not
  suit a large collection.
- **Evidence:** [search](../eval/results/phaseD_summary.md), [answers](../eval/results/phaseE_summary.md)

## 7. Remove the section cap
*Agreed 2026-12-24. The code still has it.*
- **Found:** limiting each section to two chunks never changed a top-5 result, at 28 or 50 papers.
- **Decision:** remove it, because it is a setting with no effect to explain.
- **Evidence:** [search](../eval/results/phaseD_summary.md)

## 8. Flag numbers, do not rewrite them
*2026-12-24. Made without a significant result.*
- **Problem:** the first version asked the model to rewrite any answer with a number missing from the excerpts.
- **Found:** it fixed no wrong answers and broke 2 or 3 correct ones per run. Of 46 flagged numbers, 33 do appear in the
  papers. The PDF parser had split some of them ("0 _._ 786"), so the check could not find them.
- **Decision:** leave the answer alone and list unverified numbers under it. Split numbers are now read correctly.
- **Result:** 0.939 correct against 0.929 (1 gained, none lost): no worse, not measurably better.
- **Why it was changed anyway:** a check that can be wrong should inform the reader, not edit a correct answer.
- **Evidence:** [number check](../eval/results/phaseE_summary.md), [final run](../eval/results/phaseF_summary.md)

## 9. Keep the 27B model as default, offer 4B
*2026-12-24. Provisional.*
- **Found:** the 4B model scored 0.918 correct against 0.929.
- **Problem with that number:** its saved answers included the model's private reasoning, which the judge also read.
- **Result with the reasoning removed (2026-12-26):** 0.939 against 0.929 (1 gained, none lost, p = 1.0). No difference found.
- **Withdrawn:** an earlier note said the 27B "earns its size by knowing when not to answer". That came from the score
  dropped in entry 12.
- **Decision:** 27B stays the default for now, because the 4B has only been tested on the original 28 papers. 4B is used in the
  quick try.
- **Next:** test the 4B on 50 papers and the 104 new-paper questions. If it holds, the smaller model should be the default.
- **Evidence:** [paired test](../eval/results/compare_E_new_t28_vs_E_4b_t28_stripped.md)

## 10. Rewrite follow-up questions before searching
*Tested 2026-12-25*
- **Problem:** search runs before the model sees the conversation, so "how does it compare?" finds nothing.
- **Result:** the right paper was cited in 16 of 16 conversations with rewriting and 7 of 16 without (p = 0.004).
- **Limit:** this checks the citation, not the answer.
- **Evidence:** [final checks](../eval/results/phaseF_summary.md)

## 11. Leave thinking mode off
*2026-12-25*
- **Found:** the same verdict on all 20 questions tried, with and without it.
- **Limit:** 20 questions would only show a large effect.
- **Evidence:** [final checks](../eval/results/phaseF_summary.md)

## 12. Replace the off-topic score
*2026-12-26*
- **Problem:** "declined" asked the judge one unclear question, and reading the answers showed it did not measure what its
  name said.
- **Decision:** ask two separate questions: did the answer say the papers don't cover this, and did it answer anyway? A "yes"
  needs a quote that is really in the answer, because a first try showed a judge inventing some verdicts.
- **Effect:** the old "off-topic declined" rates are withdrawn.
- **Result:** no model or search setup is reliably better at this. The current default says its papers don't cover the
  question in only 10 or 11 of 25 answers, and gives no warning in 6 or 7.
- **Judges:** they agree on 113 of 125 answers for the first question and 109 for the second.
- **Next:** entry 14.
- **Evidence:** [both judges](../eval/results/oos_check.md)

## 13. Two LLM judges, no human check
*2026-12-26*
- **Options:** checking 19 disputed verdicts by hand, or having a second, different model score the headline runs.
- **Decision:** the second judge (gpt-oss:20b), and say plainly that no human checked the scores.
- **Known so far:** on the old default, the two judges agreed on 94 of 98 answers (κ = 0.88), and the main judge was the more
  lenient in all 4 disagreements.
- **Cost:** two models can share the same mistakes. If the 80% → 93% gain does not hold under the second judge, the headline
  changes.
- **Result (same day):** it holds. The second judge gives 79% → 93% (+14 points [+7, +21], 14 gained, none lost). On the four headline runs
  the judges agreed on 387 of 392 answers, and the main judge was the more lenient in all 5 others.
- **Evidence:** [before and after](../eval/results/compare_baseline_timed_r1_gptoss_vs_E_new_t28_gptoss.md),
  [4B and 27B](../eval/results/compare_E_new_t28_gptoss_vs_E_4b_t28_stripped_gptoss.md)

## 14. Say in code when the papers don't cover a question
*2026-12-26*
- **Problem:** when the gate found nothing, the current default still left that out of 6 or 7 of 17 answers (entry 12).
- **Options:** a firmer prompt, which is still up to the model; or adding the sentence in code, which already knows.
- **Decision:** code puts it first in the answer. If a paper was fetched from arXiv, it names that paper instead. It stays
  silent if the model's own search found a local paper after all, so the sentence is never wrong about that.
- **Cost:** some answers now say it twice.
- **Limits:** it cannot help when the gate wrongly lets a question through (8 of 25 off-topic questions). The scores in the
  reports were measured before this change; it is covered by unit tests, not by a new scored run.
- **Evidence:** `eval/test_coverage_note.py`

## Adding an entry
Add it in the same commit as the change: the problem, the options tried, the decision, what it cost, its limits, and a link
to the evidence. Mark it Open, Provisional or Decided.
