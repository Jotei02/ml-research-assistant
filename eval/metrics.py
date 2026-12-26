# eval/metrics.py
"""Pure metric functions (stdlib only) so they can be unit-tested without any model."""

from eval.make_gold import norm


def is_relevant(evidence, chunk_text: str) -> bool:
    """A chunk is relevant if it contains the gold evidence quote.
    `evidence` may be one quote or a list (general questions that several papers answer:
    any one of them counts). Labelling by quote, not chunk id, keeps gold valid across re-chunking."""
    quotes = [evidence] if isinstance(evidence, str) else list(evidence)
    t = norm(chunk_text)
    return any(norm(q) in t for q in quotes)


def first_relevant_rank(evidence: str, chunk_texts: list[str]):
    """1-based rank of the first chunk containing the evidence, or None."""
    for i, t in enumerate(chunk_texts, 1):
        if is_relevant(evidence, t):
            return i
    return None


def summarize_ranks(ranks: list, k: int) -> dict:
    """ranks: list of first-relevant ranks (None = miss). Hit@k and MRR@k."""
    n = len(ranks)
    if n == 0:
        return {"n": 0, f"hit@{k}": 0.0, f"mrr@{k}": 0.0}
    hits = [r for r in ranks if r is not None and r <= k]
    return {
        "n": n,
        f"hit@{k}": len(hits) / n,
        f"mrr@{k}": sum(1.0 / r for r in hits) / n,
    }


def gate_sweep(in_scores: list[float], out_scores: list[float], thresholds: list[float]) -> list[dict]:
    """Gate decision: pass to local answering iff best rerank score >= threshold.
    Positive class = question is answerable from the corpus.
      precision = passed questions that really are in-corpus
      recall    = in-corpus questions that passed
    fp = out-of-corpus question answered from irrelevant chunks (hallucination risk)
    fn = in-corpus question wrongly sent to ArXiv / abstained (wasted call, missed answer)"""
    rows = []
    for t in thresholds:
        tp = sum(s >= t for s in in_scores)
        fn = len(in_scores) - tp
        fp = sum(s >= t for s in out_scores)
        tn = len(out_scores) - fp
        precision = tp / (tp + fp) if (tp + fp) else 1.0   # nothing passed: vacuously precise
        recall = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
        rows.append({"threshold": t, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
                     "precision": precision, "recall": recall, "f1": f1})
    return rows


def frange(lo: float, hi: float, step: float) -> list[float]:
    out, x = [], lo
    while x <= hi + 1e-9:
        out.append(round(x, 4))
        x += step
    return out


# ── Paired comparison statistics ─────────────────────────────────────────────
# Two configs answered the same questions; a, b are 0/1 per question (or Hit@k 0/1).
# Replaces the "±2 questions is noise" rule of thumb with an interval and a test.

def bootstrap_diff_ci(a: list[int], b: list[int], n_boot: int = 10000, alpha: float = 0.05,
                      seed: int = 0) -> dict:
    """Paired bootstrap CI for mean(b) - mean(a). Resamples questions, keeping each pair."""
    import random
    if len(a) != len(b) or not a:
        raise ValueError("need two equal-length, non-empty paired lists")
    n, rng = len(a), random.Random(seed)
    d = [y - x for x, y in zip(a, b)]
    boots = sorted(sum(d[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    lo = boots[int(alpha / 2 * n_boot)]
    hi = boots[min(n_boot - 1, int((1 - alpha / 2) * n_boot))]
    return {"diff": round(sum(d) / n, 4), "ci_low": round(lo, 4), "ci_high": round(hi, 4),
            "n": n, "significant": not (lo <= 0 <= hi)}


def mcnemar_exact(a: list[int], b: list[int]) -> dict:
    """Exact two-sided McNemar test on discordant pairs (binomial, p=0.5).
    wins = b right where a wrong; losses = a right where b wrong."""
    from math import comb
    wins = sum(1 for x, y in zip(a, b) if y > x)
    losses = sum(1 for x, y in zip(a, b) if x > y)
    m = wins + losses
    if m == 0:
        return {"wins": 0, "losses": 0, "p": 1.0}
    tail = sum(comb(m, i) for i in range(0, min(wins, losses) + 1)) / 2 ** m
    return {"wins": wins, "losses": losses, "p": round(min(1.0, 2 * tail), 4)}
