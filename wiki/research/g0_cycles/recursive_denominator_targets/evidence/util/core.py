"""Exact cyclic numerators, primitive roots and literal target decoding."""
import itertools
from fractions import Fraction as F
from pathlib import Path
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
SOURCE_ASSET = Path(__file__).resolve().parents[3] / 'integral_return_folding/evidence/assets/binary_targets.json'

def require(ok, detail='exact obligation failed'):
    if not ok:
        raise AssertionError(detail)

def V(w):
    n = a = 0
    for c in w:
        n = 3 * n + (1 << a)
        a += c
    return (n, (1 << a) - 3 ** len(w))

def prim(w):
    w = tuple(w)
    for p in range(1, len(w) + 1):
        if len(w) % p == 0 and w[:p] * (len(w) // p) == w:
            return (w[:p], len(w) // p)

def rank(w):
    u, _ = prim(w)
    return (sum(u) - len(u), sum((c > 1 for c in u)))

def comps(total, k):
    if k == 1:
        yield (total,)
        return
    for a in range(1, total - k + 2):
        for v in comps(total - a, k - 1):
            yield ((a,) + v)

def exchange(w):
    k = len(w)
    a = sum(w)
    if not (1 << a > 3 ** k and a < 2 * k):
        raise AssertionError('exact obligation failed')
    if not all((w[i] != 1 or w[(i + 1) % k] != 1 for i in range(k))):
        raise AssertionError('exact obligation failed')
    s = next((i for i in range(k) if w[i] == 1 and w[(i + 1) % k] == 2 and (w[(i + 2) % k] == 2)))
    y = w[s:] + w[:s]
    x = y[1:] + y[:1]
    z = y[2:] + y[:2]
    cols = lambda v: tuple((j for j, c in enumerate(v) for _ in range(c - 1)))
    cy, cx, cz = map(cols, (y, x, z))
    out = []
    for ye, xe, ze in zip(cy, cx, cz):
        if not ze in (ye, xe):
            raise AssertionError('exact obligation failed')
        out.append(ye if ze == xe else xe)
    if not (out == sorted(out) and len(set(out)) < a - k):
        raise AssertionError('exact obligation failed')
    t = [1] * k
    for j in out:
        t[j] += 1
    t = tuple(t)
    ny, d = V(y)
    nt, dt = V(t)
    if not 8 * nt == 11 * ny - d:
        raise AssertionError('exact obligation failed')
    return (y, t)
def decode(n, d, k, a):
    if n.denominator != 1 or n <= 0 or n.numerator % 2 == 0:
        return None
    start = x = int(n)
    word = []
    total = 0
    for _ in range(k):
        y = 3 * x + d
        if y <= 0:
            return None
        c = (y & -y).bit_length() - 1
        if c < 1:
            return None
        x = y >> c
        total += c
        word.append(c)
        if total > a:
            return None
    if x != start or total != a:
        return None
    if not V(word) == (start, d):
        raise AssertionError('exact obligation failed')
    return tuple(word)
