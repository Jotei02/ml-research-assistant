# retrieval/bm25.py
"""Plain Okapi BM25 over the chunks of the current Chroma collection, for hybrid search
(SEARCH=hybrid in retriever.py). Built once per process from collection.get(); 50 papers
is a few thousand chunks, so a pure-Python index is fast enough and adds no dependency."""
import math
import re
from collections import Counter

_TOKEN_RE = re.compile(r"[a-z0-9]+(?:[.\-][a-z0-9]+)*")
STOP = set("a an and are as at be by for from has have in is it its of on or that the this "
           "to was were what which with how does do did why".split())


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN_RE.findall(text.lower()) if t not in STOP]


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.tfs = [Counter(tokenize(d)) for d in docs]
        self.lens = [sum(tf.values()) for tf in self.tfs]
        self.avg = sum(self.lens) / max(len(self.lens), 1)
        df = Counter(t for tf in self.tfs for t in tf)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def scores(self, query: str) -> list[float]:
        q = tokenize(query)
        out = []
        for tf, ln in zip(self.tfs, self.lens):
            s = 0.0
            for t in q:
                f = tf.get(t)
                if f:
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * ln / self.avg))
            out.append(s)
        return out

    def top(self, query: str, n: int) -> list[int]:
        sc = self.scores(query)
        return [i for i in sorted(range(len(sc)), key=sc.__getitem__, reverse=True)[:n] if sc[i] > 0]


def rrf(rankings: list[list[str]], k: int = 60) -> list[str]:
    """Reciprocal rank fusion of id lists, best first."""
    score: dict[str, float] = {}
    for ranking in rankings:
        for r, i in enumerate(ranking):
            score[i] = score.get(i, 0.0) + 1.0 / (k + r + 1)
    return sorted(score, key=score.__getitem__, reverse=True)
