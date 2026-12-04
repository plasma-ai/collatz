
from common import ASSETS, LOCAL_WORD, OUTPUT, require
import contextlib
import io
import itertools
import json
import random
from pathlib import Path

from source import norm_num, source
from verify import encl, pairs, triples


def brute(D, ns, p=3):
    ps = any(0 < norm_num(ns[i] - ns[j], p=p, even=True) < D
             for i, j in itertools.combinations(range(len(ns)), 2))
    odd = False
    for h in (1, 2, 3):
        for ix in itertools.combinations(range(len(ns)), h):
            for cs in itertools.product((-2, -1, 1, 2), repeat=h):
                if sum(cs) % 2 and norm_num(sum(c * ns[i] for c, i in zip(cs, ix)), p=p) < D:
                    odd = True
    return ps, odd


rng = random.Random(79)
cases = [([2] * k, 3, 1) for k in range(1, 7)]
cases += [([1, 2], 3, -1), ([1, 1, 1, 2, 1, 1, 4], 3, -1)]
cases += [([1, 1, 5], 5, 1), ([1, 3, 3], 5, 1)]
cases += [([1, 2, 2], 3, 1), ([1, 1, 3], 3, 1)]
while len(cases) < 60:
    w = [rng.randint(1, 4) for _ in range(rng.randint(2, 8))]
    if 2 ** sum(w) > 3 ** len(w):
        cases.append((w, 3, 1))
for w, p, c in cases:
    D, ns, ls = source(w, p=p, c=c)
    b = brute(D, ns, p)
    if p == 5:
        require((b == (False, False)), 'checks: 37')
        continue
    ix, ns, lo, hi = encl(D, ns)
    ls = [ls[i] for i in ix]
    for T in (2, 5, 20):
        with contextlib.redirect_stdout(io.StringIO()):
            got = (pairs(D, ns, ls, lo, hi)['exists'],
                   triples(D, ns, ls, lo, hi, T=T)['exists'])
        require((got == b), (w, T, b, got))
print(json.dumps(dict(cases=len(cases), levels=[2, 5, 20], status='PASS')))
