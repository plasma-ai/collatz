"""Complete finite compilation of the finishing parameter, with no t cutoff."""
from paths import OUT, ASSETS
import json
import sys
import time
from fractions import Fraction as F
from functools import cache
from pathlib import Path
base = OUT
from core import counts
from heads import forward_rational
Q = F(2, 3)

@cache
def power(j):
    return Q ** j

def upper(ratio):
    j = 0
    if ratio > 1:
        while power(j) < ratio:
            j -= 1
    else:
        while power(j + 1) >= ratio:
            j += 1
    return j

def patterns(w, p=''):
    if w == 0:
        yield p
    if w >= 1:
        yield from patterns(w - 1, p + 'u')
    if w >= 2:
        yield from patterns(w - 2, p + 'p')

def check(ok, detail):
    if not ok:
        raise RuntimeError(detail)

def solve(d):
    start = time.monotonic()
    families = []
    calls = 0
    for beta in range(2 - d, 6 - d):
        for alpha in range((2 * beta + 2 * d - 4) // 3 + 1, beta + 1):
            for pat in patterns(beta - alpha):
                u = pat.count('u')
                gamma = alpha - u
                coeff = []
                seen_u = 0
                for i, ch in enumerate(pat):
                    seen_u += ch == 'u'
                    coeff.append(F(4 ** i, 3 ** seen_u))
                target = 2 - F(2) ** (d + beta - 2) / F(3) ** alpha

                def visit(i, prev, A, js):
                    nonlocal calls
                    calls += 1
                    if i == len(pat):
                        if A != 0:
                            return
                        t0 = max(0, prev - gamma, d - 1)
                        pieces = []
                        j0 = 0
                        for j, ch in zip(js, pat):
                            pieces.extend(['o' * (j - j0), ch])
                            j0 = j
                        pieces.append('o' * (t0 + gamma - j0))
                        C = ''.join(pieces)
                        if C.startswith('ou'):
                            return
                        ell = (alpha + 1) // 2
                        ratio = F(2) ** (beta + d - 2 - 3 * ell) * F(3) ** (2 * ell - alpha)
                        check(ratio < 1, 'strict paying finish')
                        for t in (t0, t0 + 1, t0 + 257):
                            W = C + 'o' * (t - t0)
                            check(counts(W) == (t + alpha, t + beta), 'parametric counts')
                            check(forward_rational(W, -2) == -F(3) ** t * F(2) ** (d - t - 2), 'parametric monomial identity')
                        families.append(dict(d=d, t=t0, s=d - t0, C=C, da=alpha, db=beta + d - 2, ratio=str(ratio), k_min=max(1, t0 - d), r_min=max(1, ell)))
                        return
                    if A <= 0:
                        return
                    limit = upper(A / sum(coeff[i:]))
                    for j in range(prev, limit + 1):
                        visit(i + 1, j, A - coeff[i] * power(j), js + [j])
                visit(0, 0, target, [])
    out = dict(d=d, families=families, calls=calls, seconds=time.monotonic() - start, t_cutoff=None, complete=True)
    return out
for d in map(int, sys.argv[1:] or ['-1', '-2', '-3', '-4', '-5', '-6']):
    out = solve(d)
    (base / f'monomial_table_{d}.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(dict(d=d, families=len(out['families']), calls=out['calls'], best=min((F(x['ratio']) for x in out['families']), default=None).__str__(), seconds=out['seconds'])), flush=True)
