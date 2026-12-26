# Design teardown: what each part is worth

This document takes a local research assistant apart, stage by stage. For each stage: why it exists, what it
measurably adds, what it costs, and how it fails. The system answers questions about 50 papers on physiological
signals (blood pressure, ECG, PPG, ballistocardiography) with a 27B model on local hardware.

**How to read the numbers.** Comparisons are paired: both versions answer the same questions. Brackets are 95%
bootstrap intervals, and p comes from an exact McNemar test. A change counts as real only if the interval excludes
zero *and* p < 0.05. "28" and "50" are the original and full paper sets; the larger index contains the smaller one.

| Question set | Size | Used for |
| --- | --- | --- |
| Original | 98 | Tuning and comparison; questions on the first 28 papers |
| New-paper | 104 | Check on unseen questions, written on the 22 added papers |
| Table | 20 | Answers that sit in a table |
| Off-topic | 25 | Not covered by the papers: 13 near misses, 12 unrelated |

## The path of a question

```mermaid
flowchart LR
    Q[question] --> C[condense<br/>follow-ups only]
    C --> D[dense search<br/>top 15]
    C --> B[BM25<br/>top 15]
    D --> F[fuse ranks] --> R[reranker] --> T[top 8]
    T --> G{best score<br/>≥ 0.632?}
    G -- yes --> L[27B model answers<br/>from excerpts]
    G -- no --> X[search arXiv]
    X --> L
    L --> N[number check] --> A[answer + citations]
```

## Stage cards

### Parsing and chunking
- **Why it exists:** papers are too long for the prompt, and citations need a section to point to.
- **Measured:** three ways of handling tables made no significant difference on the original questions. On table
  questions, giving each table its own chunk cut dense Hit@5 from 0.60 to 0.20 (−0.40 [−0.65, −0.15], p = 0.02).
- **Why:** a table alone is mostly numbers, so its embedding says little about what it is about. The final search
  setup brings it back to 0.60.
- **How it fails:** end to end, only 0.45 of table questions are answered correctly, though the table's paper is
  always cited. Tables are the weakest part of the system.
- **Open:** indexing tables both alone and in their text found more of them (0.80 against 0.60), but 20 questions are
  too few to be sure ([decision log](decisions.md), entry 5).

### Embeddings
- **Why it exists:** finds passages that mean the same thing in different words.
- **Measured:** moving from MiniLM to qwen3-embedding raised Hit@5 from 0.490 to 0.714 (+0.225 [+0.112, +0.337],
  p < 0.001). bge-m3 scored lower than qwen3-embedding (0.643 vs 0.735), but not significantly (p = 0.08).
- **Cost:** 10% of answer time, mostly the model server switching between the embedder and the answer model.

### Hybrid search (BM25 + dense)
- **Why it exists:** embeddings blur exact terms such as acronyms, dataset names and numbers.
- **Measured:** alone, +0.071 Hit@5 [−0.010, +0.153], p = 0.17: not established. Combined with the strong
  reranker it is the best setup on every question set.
- **Cost:** close to nothing at this size. The index is in memory and rebuilt at start-up, which would not hold
  for a large collection.

### Reranker
- **Why it exists:** search compares the question and passage separately; a reranker reads them together.
- **Measured, with a small model (ms-marco MiniLM):** Hit@5 went down, by 0.05 to 0.10. Neither drop is significant
  on its own (p = 0.36 and 0.09).
- **Measured, with a strong model (bge-reranker-v2-m3) plus hybrid search:** 0.735 → 0.888
  (+0.153 [+0.061, +0.245], p = 0.003). On the new-paper questions, 0.702 → 0.856 (p = 0.002).
- **What it changed downstream:** correct answers rose from 0.796 to 0.929 (+0.133 [+0.071, +0.204]; 13 questions
  gained, none lost). The answer model did not change.
- **Lesson:** an earlier version of this project concluded that rerankers don't help. That was a fact about one
  small model.
- **Cost:** needs a GPU to be quick; about 13 s per question on a laptop CPU.

### Section cap
- **Why it exists:** stops one long section from filling the context.
- **Measured:** never changed a Hit@5 result. It can be removed.

### Gate
- **Why it exists:** decides whether the local papers cover the question at all.
- **Measured:** at 0.632 it keeps 96 of 98 answerable questions and blocks 17 of 25 off-topic ones. The best
  threshold was the same at 28 and 50 papers.
- **How it fails:** near misses. "How is blood glucose estimated from PPG?" scores 0.98 although no paper covers it.
  Relevance is not the same as answerability, and a better reranker does not fix that.
- **Caveat:** the threshold was chosen on the same questions it is scored on, so these counts are optimistic.

### Answer model
- **Why it exists:** turns excerpts into a cited answer.
- **Measured:** a 4B model gets 0.939 correct against 0.929 for the 27B model (1 gained, none lost, p = 1.0), on the
  original questions and 28 papers. It has not been tested on the newer papers.
- **A bug on the way:** the 4B's saved answers included its private reasoning. With the reasoning left in, it scored 0.918.
  It is now removed from every answer.
- **Cost:** 83% of answer time.
- **Thinking mode:** no gain on the 20 questions tried. It gave the same verdict on every one (19 of 20 correct), so it
  stays off. Twenty questions would only reveal a large effect.

### Follow-up rewriting
- **Why it exists:** search runs before the model sees the conversation, so "how does it compare?" finds nothing.
- **Measured:** on 16 two-turn conversations, the right paper was cited in all 16 with rewriting and in 7 without it
  (9 gained, none lost, p = 0.004). This checks the citation, not whether the answer is correct.

### Number check
- **Why it exists:** an invented figure is the most damaging mistake a research assistant can make.
- **Measured:** the first version rewrote any answer containing a number missing from the excerpts. Two runs without
  it scored 0.949 and 0.959, against 0.929 with it. Neither gap is significant, but there is no sign it helped.
- **Why:** of 46 flagged numbers, 33 do appear in the papers. Some were in the retrieved excerpt itself, but the PDF
  parser had split them ("0 _._ 786"), so the check could not find them. It was asking the model to remove correct
  figures.
- **Now:** split numbers are read correctly, the answer is left alone, and unverified numbers are listed under it.
  Rerun this way, the full system scored 0.939 against 0.929 (1 gained, none lost, p = 1.0): no worse, not
  measurably better. It flagged 7 of the 98 answers, and 5 of those 7 were judged correct, so a flag means "check
  this", not "this is wrong".

### Fetching new papers
- When the gate finds nothing, the assistant can download the best arXiv match and answer from it. It is a
  convenience, is not evaluated here, and was off in every run.

## Off-topic questions
The gate sends 25 off-topic questions either to the local papers (a mistake) or to arXiv. In the second case a good
answer says that the local papers don't cover the question. Two judges read every answer, and a "yes" counted only with
a quote that is really in the answer. Ranges show the two judges.

| Setup | Answered from local papers | Said they don't cover it | No warning |
| --- | --- | --- | --- |
| Before, 28 papers | 8 | 12 | 5 |
| New search, 28 papers | 6 | 13 | 6 |
| Same, 4B model | 6 | 17–18 | 1–2 |
| New search, 50 papers | 8 | 14 | 3 |
| **Current default, 50 papers** | 8 | 10–11 | 6–7 |

- **No setup is reliably better than another.** With 25 questions, even the 4B's lead (p = 0.125 and 0.22) could be chance.
- **The weak point is real in every setup:** some answers come from the model's own knowledge or arXiv without saying that the local
  papers don't cover the question.
- **The fix was code, not a better model:** the code already knows when the gate found nothing, so it now puts that sentence
  first in the answer. The table was measured before this change.
- An earlier version used one "declined" score. Its question to the judge was unclear, so those rates are withdrawn.
- Counts and agreement between judges: [oos_check.md](../eval/results/oos_check.md).

## Growing from 28 to 50 papers
- **Hit@5:** 0.888 → 0.878, one question.
- **Correct answers:** 0.929 at both sizes, with the same verdict on all 98 questions, although 24 answers now cite
  an added paper.
- **Off-topic questions answered from local papers:** 6 of 25 → 8 of 25, too few to call a difference.
- This shows the system holds at twice the size. It says nothing about thousands of papers.

## Where the time goes
One question at a time on two T4 GPUs, 55 questions: median 61 s, and 94 s at the 90th percentile.

| Stage | Share of time |
| --- | --- |
| Writing the answer (including arXiv calls) | 83% |
| Local search (10 points of it is embedding the question) | 13% |
| Rewriting numbers (since removed) | 4% |

Better retrieval was almost free. Making this fast means changing the answer model or how it is served.

## Compared with Claude Code
The question here is whether a small local system gives up accuracy against a frontier assistant. Claude Code
(Claude Opus 5.6, web search and page fetching only) answered 30 of the same questions, 15 from each question set, and
the same judge scored both.

| | Local assistant | Claude Code |
| --- | --- | --- |
| Correct, 29 questions | 27 | 27 |
| Cited the paper the question came from | 28 | 22 |
| Median time | 61 s (separate 55-question run, two T4 GPUs) | 31 s |
| 10 off-topic questions | limited to its papers and arXiv, with mixed results (see Off-topic questions) | answered all 10 |

- **Accuracy:** no difference found (0.00 [−0.10, +0.10]). The sample cannot rule out a gap of about 10 points.
- **One question is left out.** Claude Code can see the account's email address, and in one answer it used that to
  guess which paper was meant. That answer was judged wrong. With it included the score is 28 to 27 of 30, still no
  difference. The other 29 answers show no sign of using it, but it could not be switched off.
- **How each one fails:** Claude Code could not open one paper's PDF and said so. The local assistant had the right
  paper but missed results given per subject.
- **What this does not show:** the questions were written from papers the local assistant already holds, which favours
  it. Claude Code needs no indexing and is not limited to 50 papers.

## How far to trust the evaluation
- **Questions are written by an LLM** from the papers, then filtered by LLM judges. They are cleaner than what real
  users ask.
- **The judges are LLMs, and no human checked the scores.** A second, different judge re-scored the same saved answers of the four
  headline runs and agreed on 387 of 392. The main judge was the more lenient in all 5 disagreements:

  | Correct answers | Main judge (gemma4:26b) | Second judge (gpt-oss:20b) |
  | --- | --- | --- |
  | Before, 28 papers | 79.6% | 78.6% |
  | New search, 28 papers | 92.9% | 92.9% |
  | Same, 4B answer model | 93.9% | 91.8% |
  | Current default, 50 papers | 93.9% | 91.8% |

  The main gain holds under the second judge: +14 points [+7, +21], 14 gained, none lost. The 4B and 27B models are not reliably different
  under either. The table-question and 104-question scores have only the main judge. Two models can still share a mistake.
- **Rerunning is stable:** the previous default, run twice on different hardware, gave identical verdicts on all
  98 questions.
- **Small sets:** 25 off-topic and 20 table questions only reveal large effects.
- **One field:** nothing here shows the results carry over to other kinds of documents.

## What I would change
**Choices I would defend**
- **Flag numbers, don't rewrite them.** A check that can be wrong should inform the reader, not edit a correct answer.
- **Put the effort into retrieval before the answer model.** It gave the largest gain here and added little time.
- **Always search the local papers first, in code.** The model never gets to skip that step.

**What I would change**
- **Remove the section cap.** It never changed a result, so it is only another setting to explain.
- **Fix tables next.** They are the weakest part. Search often finds the table, and the model then misreads it, so I
  would start with how a table is shown to the model.
- **Test the evaluator before trusting it.** One off-topic score used an unclear question and gave a wrong finding, which
  I caught only by reading the answers.

## Sources for the numbers
Per-run reports are in [eval/results/](../eval/results/). Start with
[phaseD_summary.md](../eval/results/phaseD_summary.md) for retrieval,
[phaseE_summary.md](../eval/results/phaseE_summary.md) for answers, and the `compare_*.md` files for paired tests.
