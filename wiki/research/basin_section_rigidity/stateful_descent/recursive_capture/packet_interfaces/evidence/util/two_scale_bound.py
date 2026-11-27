"""Effective exceptional strips for shared-reserve two-run heads.
The zero/zero branch is excluded by the separately written monomial/no-gain
argument; this program records its existence, not a computational proof of it.
"""

from coupled_runs import affine, head_query
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json, time, sys

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
Q = F(2, 3)


@cache
def power(j):
    return Q**j


def upper(ratio):
    if ratio <= 0:
        raise ValueError('ratio')
    j = 0
    while power(j) < ratio:
        j -= 1
    while power(j + 1) >= ratio:
        j += 1
    return j


def pats(weight, p=''):
    if weight == 0:
        yield p
    if weight >= 1:
        yield from pats(weight - 1, p + 'u')
    if weight >= 2:
        yield from pats(weight - 2, p + 'p')


def solve(B, cap=3000000):
    start = time.monotonic()
    ab, bb, c = affine(B)
    stats = dict(B=B, K=0, L=0, calls=0, templates=0, zero_zero=0)
    for beta in range(bb + 4, bb + 8):
        for alpha in range(ab + 2, beta + 1):
            da, db = (alpha - ab - 1, beta - bb - 4)
            if 2 * db - 3 * da >= 0:
                continue
            for pat in pats(beta - alpha):
                stats['templates'] += 1
                coeff = []
                u = 0
                for i, ch in enumerate(pat):
                    u += ch == 'u'
                    coeff.append(F(4**i, 3**u))
                A = 2 - F(3) ** (ab + 1 - alpha) * F(2) ** (beta - bb - 4)
                D = F(3) ** (ab - alpha) * F(2) ** (beta - bb - 2)
                C = F(c) * F(2) ** (beta - bb) / F(3) ** alpha

                def count():
                    stats['calls'] += 1
                    if stats['calls'] > cap:
                        raise RuntimeError('incomplete recursion cap')

                def second(i, prev, target):
                    count()
                    if target < 0:
                        stats['L'] = max(stats['L'], upper(-target / C))
                        return
                    if target == 0:
                        if i < len(coeff):
                            stats['zero_zero'] += 1
                        return
                    if i == len(coeff):
                        return
                    hi = upper(target / sum(coeff[i:]))
                    for v in range(prev, hi + 1):
                        second(i + 1, v, target - coeff[i] * power(v))

                def first(i, prev, target):
                    count()
                    if target < 0:
                        stats['K'] = max(stats['K'], upper(-target / (D + C)))
                        return
                    if target == 0:
                        if i < len(coeff):
                            lo = min((upper((D + C) / x) for x in coeff[i:]))
                            second(i, lo, D)
                        return
                    if i == len(coeff):
                        return
                    hi = upper(target / sum(coeff[i:]))
                    for j in range(prev, hi + 1):
                        first(i + 1, j, target - coeff[i] * power(j))

                first(0, 0, A)
    stats['seconds'] = time.monotonic() - start
    checks = []
    for k in (stats['K'] + 1, stats['K'] + 2, stats['K'] + 17):
        for l in (stats['L'] + 1, stats['L'] + 3, stats['L'] + 19):
            if head_query('p' + 'o' * k + 'u' + 'o' * l + B):
                raise ValueError(('outside strips', k, l, B))
            checks.append([k, l])
    stats['outside_strip_regression'] = checks
    return stats


for B in sys.argv[1:] or ['p', 'u', 'up', 'uu', 'uop']:
    try:
        out = solve(B)
    except RuntimeError as e:
        out = dict(B=B, status='unresolved', reason=str(e))
    (OUT / f'two_scale_bound_{B}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
