"""Effective positive-offset separation for every k at one fixed B.

Only reduced heads to w=-2 and the prescribed shared-reserve cycle cash-out
are classified. Actual-unit tails and later meetings are outside this query.
"""
from paths import OUT, ASSETS
import json
import sys
import time
from fractions import Fraction as F
from functools import cache
from pathlib import Path
base = OUT
from core import counts
from heads import forward_rational, heads
Q = F(2, 3)

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)

@cache
def power(j):
    return Q ** j

def upper_exponent(ratio):
    """Largest integer j with Q**j >= ratio, for positive rational ratio."""
    if ratio <= 0:
        raise RuntimeError('positive ratio required')
    j = 0
    if ratio > 1:
        while power(j) < ratio:
            j -= 1
    else:
        while power(j + 1) >= ratio:
            j += 1
    return j

def patterns(weight, prefix=''):
    if weight == 0:
        yield prefix
    if weight >= 1:
        yield from patterns(weight - 1, prefix + 'u')
    if weight >= 2:
        yield from patterns(weight - 2, prefix + 'p')

def realize(pattern, js, total):
    prev = 0
    pieces = []
    for ch, j in zip(pattern, js):
        check(prev <= j <= total, ('ordered odd runs', js, total))
        pieces.extend(['o' * (j - prev), ch])
        prev = j
    pieces.append('o' * (total - prev))
    return ''.join(pieces)

def solve(B):
    start = time.monotonic()
    ab, bb = counts(B)
    offset = forward_rational(B, 0)
    check(offset > 0, 'nonzero B offset')
    c = int(offset * (1 << bb))
    check(F(c, 1 << bb) == offset, 'affine numerator')
    families = []
    exception_bound = 0
    templates = 0
    recursions = 0
    for beta in range(bb + 2, bb + 6):
        for alpha in range(ab + 1, beta + 1):
            if 2 * beta - 3 * alpha >= 2 * bb + 4 - 3 * ab:
                continue
            for pat in patterns(beta - alpha):
                templates += 1
                u = pat.count('u')
                gamma = alpha - u
                coeff = []
                seen_u = 0
                for i, ch in enumerate(pat):
                    seen_u += ch == 'u'
                    coeff.append(F(4 ** i, 3 ** seen_u))
                A = 2 - F(3) ** (ab - alpha) * F(2) ** (beta - bb - 2)
                C = F(c) * F(2) ** (beta - bb) / F(3) ** alpha

                def suffix(i, prev, target, vs, out):
                    if i == len(pat):
                        if target == 0:
                            out.append(tuple(vs))
                        return
                    if target <= 0:
                        return
                    low = upper_exponent(target / coeff[i])
                    if coeff[i] * power(low) > target:
                        low += 1
                    for v in range(max(prev, low), gamma + 1):
                        suffix(i + 1, v, target - coeff[i] * power(v), vs + [v], out)

                def prefix(i, prev, target, js):
                    nonlocal exception_bound, recursions
                    recursions += 1
                    if target < 0:
                        exception_bound = max(exception_bound, upper_exponent(-target / C))
                        return
                    if target == 0:
                        if i == len(pat):
                            return
                        low = min((upper_exponent(C / x) for x in coeff[i:]))
                        candidates = []
                        suffix(i, low, C, [], candidates)
                        for vs in candidates:
                            kmin = max(1, prev - vs[0], -gamma)
                            row = dict(B=B, alpha=alpha, beta=beta, pattern=pat, fixed_js=js, relative_js=list(vs), k_min=kmin, gamma=gamma)
                            da = alpha - ab
                            db = beta - bb - 2
                            ell = (da + 1) // 2
                            ratio = F(2) ** (db - 3 * ell) * F(3) ** (2 * ell - da)
                            check(ratio < 1, 'paying family')
                            row.update(ratio=str(ratio), r_min=max(1, ell))
                            for k in (kmin, kmin + 1, kmin + 19):
                                all_js = js + [k + v for v in vs]
                                H = realize(pat, all_js, k + gamma)
                                check(counts(H) == (k + alpha, k + beta), 'family counts')
                                check(forward_rational(H, -2) == forward_rational('p' + 'o' * k + B, -2), 'family identity')
                            row['sample_head'] = realize(pat, js + [kmin + v for v in vs], kmin + gamma)
                            families.append(row)
                        return
                    if i == len(pat):
                        return
                    maximum = upper_exponent(target / sum(coeff[i:]))
                    for j in range(prev, maximum + 1):
                        prefix(i + 1, j, target - coeff[i] * power(j), js + [j])
                prefix(0, 0, A, [])
    exceptions = []
    for k in range(1, exception_bound + 1):
        f = 'p' + 'o' * k + B
        af, bf = counts(f)
        for ah, bh, H in heads(forward_rational(f, -2), -2):
            da = ah - af
            db = bh - bf
            ell = (da + 1) // 2
            ratio = F(2) ** (db - 3 * ell) * F(3) ** (2 * ell - da)
            if ratio < 1:
                exceptions.append(dict(k=k, head=H, ratio=str(ratio)))
    out = dict(B=B, templates=templates, recursions=recursions, exceptional_k_bound=exception_bound, families=families, finite_paying_heads=exceptions, seconds=time.monotonic() - start, scope='all k for reduced -3 heads and shared-reserve cash-out only')
    return out
Bs = sys.argv[1:] or ['p', 'u', 'uop']
for B in Bs:
    out = solve(B)
    (base / f'eventual_heads_{B}.json').write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ('families', 'finite_paying_heads')}) + ' families=' + str(len(out['families'])) + ' finite=' + str(len(out['finite_paying_heads'])), flush=True)
