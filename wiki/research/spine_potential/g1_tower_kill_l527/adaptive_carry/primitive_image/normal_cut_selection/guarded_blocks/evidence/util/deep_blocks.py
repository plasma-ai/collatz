"""Complete formal source words and their normal-cut setup."""

# ruff: noqa: E402
from bootstrap import OUT
from math import isqrt

HERE = OUT
import joint as J

cs, ex, norms, B8 = J.cs, J.exchange, J.norms, J.B8


def make_word(kind, count=1500):
    if kind == "tm":
        ds = norms.forms.depths("tm", count)
        blocks = [[1] * d + [0] for d in ds]
    elif kind == "burst":
        blocks = []
        for i in range(count):
            d = 16 + i
            b = (3 * (d + 1) - (isqrt(d - 1) + 1) - 2) // 4
            blocks.append([1] * d + [0] + [1, 0] * b)
    else:
        blocks = []
        ds = [16 + (i + 1).bit_length() - 1 for i in range(count + 1)]
        for i, d in enumerate(ds[:-1]):
            b = (3 * ds[i + 1] - (isqrt(d - 1) + 1) - 2) // 4
            blocks.append([1] * d + [0] + [1, 0] * b)
    data = []
    O = T = 0
    for i, w in enumerate(blocks):
        d = next((j for j, b in enumerate(w) if not b), len(w))
        data.append(dict(i=i, J=O, t=T, d=d))
        O += sum(w)
        T += len(w)
    return ([b for w in blocks for b in w], data)


def setup(word, N):
    original = cs.burst_word
    cs.burst_word = lambda _: word
    try:
        return ex.setup("burst", N)
    finally:
        cs.burst_word = original


def horizon(f, N):
    return N + (1 + sum((c for j, c in f.items() if j <= N))).bit_length()


def maxrun(w):
    m = r = 0
    for b in w:
        r = r + 1 if b else 0
        m = max(m, r)
    return m
