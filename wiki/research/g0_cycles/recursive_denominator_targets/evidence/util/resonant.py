"""Exact supplementary resonant A/B interface, distinct from binary coverage."""
import itertools
import math
from .core import V, prim, rank, require

def two_exit(k, a, g):
    e = a - k
    d = (1 << a) - 3 ** k
    t = (1,) * (k - 1) + (e + 1,)
    if math.gcd(V(t)[0], d) == g:
        return t
    for b in range(1, e):
        for j in range(1, k):
            t = [1] * k
            t[0] += b
            t[j] += e - b
            t = tuple(t)
            if math.gcd(V(t)[0], d) == g:
                return t
    return None

def resonant():
    aa = (1, 2)
    bb = (1, 1, 3)
    rows = []
    classes = {}
    cells = set()
    for l in range(1, 15):
        for labels in itertools.product((0, 1), repeat=l):
            if prim(labels)[1] > 1:
                continue
            if labels != min((labels[i:] + labels[:i] for i in range(l))):
                continue
            w = sum((aa if c == 0 else bb for c in labels), ())
            n, d = V(w)
            if d <= 0 or d % 11:
                continue
            if prim(w)[1] > 1:
                raise AssertionError(('unexpected literal repetition', labels))
            k, a = (len(w), sum(w))
            g = math.gcd(n, d)
            key = (k, a, g)
            cells.add((k, a))
            if key not in classes:
                classes[key] = two_exit(k, a, g)
            t = classes[key]
            if not t is not None:
                raise AssertionError(('missing two-exit target', key, labels))
            if not (math.gcd(V(t)[0], d) == g and rank(t) < rank(w)):
                raise AssertionError('exact obligation failed')
            rows.append(dict(labels=labels, source=w, K=k, A=a, D=d, g=g, target=t, source_rank=rank(w), target_rank=rank(t)))
    require((len(rows), len(cells), len(classes)) == (260, 6, 7), 'resonant scope')
    print('resonant interface:', len(rows), 'primitive macro necklaces;', len(cells), 'cells;', len(classes), 'cell/gcd classes; exact two-exit targets pass', flush=True)
