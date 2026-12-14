#!/usr/bin/env python3
"""BM25 (Okapi) en Python puro para la memoria cognitiva, en CPU y sin dependencias.

Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA.
ORCID 0000-0001-8601-1963. Licencia: MIT.

score(q, d) = sum_t IDF(t) * f(t,d)*(k1+1) / (f(t,d) + k1*(1 - b + b*|d|/avgdl))
IDF(t) = ln(1 + (N - n_t + 0.5)/(n_t + 0.5))

Normalización para castellano: minúsculas, sin tildes (ñ se conserva), stopwords
y un recorte ligero de plurales (-es, -s). Embeddings: pendiente (ver README).
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from typing import Iterable, Sequence

K1 = 1.5
B = 0.75

_TOKEN_RE = re.compile(r"\w+", flags=re.UNICODE)

STOPWORDS = frozenset("""
a al algo algunas algunos ante antes como con contra cual cuando de del desde donde durante
e el ella ellas ellos en entre era es esa esas ese eso esos esta estas este esto estos fue
ha han hasta hay la las le les lo los mas me mi mucho muy nada ni no nos o otra otro para
pero poco por porque que quien se sea segun ser si sin sobre son su sus tambien tan tanto
te tiene tienen todo todos tu un una unas uno unos y ya yo cual cuales cuanto
the of and to in is for on with that this from are be by as an or at it
""".split())


def _fold(text: str) -> str:
    text = text.lower().replace("ñ", "\x00")
    text = "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn")
    return text.replace("\x00", "ñ")


def _stem(w: str) -> str:
    if len(w) > 5 and w.endswith("es") and w[-3] not in "aeiou":
        return w[:-2]
    if len(w) > 4 and w.endswith("s"):
        return w[:-1]
    return w


def tokenize(text: str) -> list[str]:
    out = []
    for w in _TOKEN_RE.findall(_fold(text or "")):
        if len(w) < 2 or w in STOPWORDS or w.isdigit():
            continue
        out.append(_stem(w))
    return out


class BM25:
    def __init__(self, docs: Sequence[Iterable[str]], k1: float = K1, b: float = B):
        self.k1, self.b = k1, b
        self.tfs = [Counter(d) for d in docs]
        self.lens = [sum(tf.values()) for tf in self.tfs]
        self.n = len(self.tfs)
        self.avgdl = (sum(self.lens) / self.n) if self.n else 0.0
        df: Counter = Counter()
        for tf in self.tfs:
            df.update(tf.keys())
        self.idf = {t: math.log(1 + (self.n - c + 0.5) / (c + 0.5)) for t, c in df.items()}

    def score(self, query_tokens: Sequence[str], i: int) -> float:
        tf, dl = self.tfs[i], self.lens[i]
        if not dl:
            return 0.0
        s = 0.0
        for t in set(query_tokens):
            f = tf.get(t, 0)
            if f:
                s += self.idf.get(t, 0.0) * f * (self.k1 + 1) / (
                    f + self.k1 * (1 - self.b + self.b * dl / (self.avgdl or 1)))
        return s

    def scores(self, query_tokens: Sequence[str]) -> list[float]:
        return [self.score(query_tokens, i) for i in range(self.n)]


def memory_document(subject: str, fact: str, keywords: Iterable[str]) -> list[str]:
    """Tokens de una memoria: el sujeto y las palabras clave pesan doble."""
    subj = tokenize(subject)
    kws = tokenize(" ".join(keywords or []))
    return subj * 2 + kws * 2 + tokenize(fact)
