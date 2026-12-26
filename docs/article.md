# I concluded rerankers don't help. I was wrong.

I built a research assistant that runs on local models and answers questions about 50 papers on physiological signals.
Then I swapped or removed its parts one at a time and re-scored it on the same questions. The most useful result
was finding out that two of my own earlier conclusions were wrong.

## The problem

Asking a language model about papers has two obvious risks: it finds the wrong passage, or it states something the
papers never said. Standard advice offers a fix for each: better embeddings, a reranker, a relevance threshold, a check
on the numbers. I wanted to know what each one was worth in a system I could take apart.

## The approach

Papers are split into chunks by section. A question goes through embedding search and keyword search, a reranker orders
the candidates, a threshold decides whether the local papers are relevant enough, and a local 27B model writes a cited
answer.

I scored it on 98 questions with known answers. Both versions in a comparison answer the same questions, and I
count a change as real only if its 95% interval excludes zero and an exact McNemar test gives p < 0.05. Before that rule,
I was reading differences of one or two questions as findings.

## What I got wrong

**"Rerankers don't help."** I tried one small reranker. The right passage landed in the top five less often, so I
turned it off and wrote that down as a finding. Later I tried a stronger one together with keyword search. The right
passage reached the top five for 89% of questions instead of 73%, and correct answers rose from 80% to 93%: 13 questions
gained, none lost. My first conclusion was about one model, not about reranking.

**"The answer model is the bottleneck."** I believed this because an early retrieval improvement had not raised the number
of correct answers. The gain to 93% came with the same answer model. Retrieval was the bottleneck; I just had not
improved it enough to see it.

## What failed

**Giving each table its own chunk.** It sounded sensible, and it cut table retrieval from 60% to 20%. A table alone is
mostly numbers, so its embedding says little about its subject. Tables are still the weakest part: only 45% of table
questions are answered correctly.

**A safety check that did not make answers safer.** The assistant rewrote any answer containing a number it could not find in
the retrieved text. When I looked at 46 flagged numbers, 33 did appear in the papers. Some were in the retrieved text
itself, but the PDF parser had turned "0.786" into "0 _._ 786", so the check missed them. It was asking the model to
remove correct figures. Now it lists unverified numbers under the answer and leaves the text alone.

**Trusting my own score.** I had a "declined off-topic questions" rate, and it told me the 27B model was better than a 4B at
knowing when not to answer. When I read the answers, that wasn't what they showed: the judge had been asked an unclear question. I
split it into two clear ones and required a real quote for every "yes". The advantage disappeared. The new scores showed
something more useful: on questions its papers don't cover, the model said so less than half the time. The fix was not a better model. The code already knew it had found nothing, so now the code says it.

## Against a frontier assistant

I gave 30 of the same questions to Claude Code with web search. On the 29 I could compare fairly, both got 27 right. The
sample is too small to rule out a gap of about 10 points, and the questions came from papers my assistant already holds,
which favours it. Claude Code was about twice as fast and is not limited to 50 papers.

## What to keep in mind

- An LLM wrote the questions and LLM judges scored the answers. No human checked these scores. Two different
  LLM judges did, and agreed on 387 of 392 answers; the second puts the main gain at 79% to 93%. They could still share a mistake.
- This is one field and 50 papers. It says nothing about thousands of documents.
- With the 27B model, an answer takes about a minute on two T4 GPUs. Writing the answer is 83% of that.

## What I learned

1. Test a stronger version of a component before concluding that the component doesn't help.
2. Read the raw outputs. The parser bug was invisible in the scores.
3. Decide what counts as a real difference before looking at the results.

The code, the questions and a report for every run are in the
[repository](https://github.com/Jotei02/ml-research-assistant). The stage-by-stage analysis is in the
[design teardown](design.md).
