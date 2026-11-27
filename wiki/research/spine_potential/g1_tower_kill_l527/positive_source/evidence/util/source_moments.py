"""Exact exploratory positive-moment source certificates; no limiting inference."""
from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path
from math import gcd, log2

from flint import fmpq_mat
import os
from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(os.environ.get('SOURCE_POSITIVITY_OUTPUT', str(Path(__file__).resolve().parents[1] / 'output')))
OUTPUT.mkdir(parents=True, exist_ok=True)
OUT = OUTPUT / 'source_moments.json'


def check(test, label):
    if not CHECKER.check(label, bool(test)):
        raise RuntimeError(label)


def val(x, p):
    x = Q(x)
    if not x:
        return None
    a, b, v = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def bits(x):
    x = Q(x)
    return log2(abs(x.numerator)) - log2(x.denominator) if x else None


def fq(x):
    return Q(int(x.numerator), int(x.denominator))


def orbit_nodes(seed, count, multiplier=3, sign=1):
    x, s, e, rows = seed, 0, 0, []
    while len(rows) < count:
        if x % 2:
            x = (multiplier * x + sign) // 2
            s += 1
        else:
            g = 0
            while x % 2 == 0:
                x //= 2
                g += 1
            rows.append((s, e, 2**e * (2**g - 1)))
            e += g
    return rows


def ramp_nodes(count):
    return [(j * (j + 3) // 2, j, 2**j) for j in range(count)]


def burst_nodes(count):
    # Complete source of the positional-H1 curved word, including shallow runs.
    word, d = [], 3
    while word.count(0) < count + 5:
        R = 1 << (d.bit_length() - 1)
        word += [1] * d + [0] + [1, 0] * (d * d // (4 * R))
        d += 1
    s, e, rows = 0, 0, []
    for p in word:
        if p:
            s += 1
        else:
            rows.append((s, e, 2**e))
            e += 1
    return rows[:count]


def certificate(name, rows, n, L, center, multiplier=3, seed=None, sign=1):
    theta = Q(2, multiplier)
    t = [theta**s for s, e, c in rows[:L]]
    w = [c * theta**s for s, e, c in rows[:L]]
    F = sum(w, Q(0))
    v = [sum((wi * (ti-center) * ti**i for ti, wi in zip(t, w)), Q(0)) for i in range(n)]
    B = [[sum((wi * (ti-center)**2 * ti**(i+j) for ti, wi in zip(t, w)), Q(0)) for j in range(n)] for i in range(n)]
    bm = fmpq_mat([[str(x) for x in row] for row in B])
    check(bm.det() > 0, 'positive definite full Gram matrix')
    z = bm.solve(fmpq_mat([[str(x)] for x in v]))
    r = sum((v[i] * fq(z[i, 0]) for i in range(n)), Q(0))
    R = F-r
    check(0 <= r <= F, 'negative or zero affine root')
    check(R > 0 or center in t, 'strict residual away from nodes')
    residual = sum((wi * (1-sum((fq(z[i,0]) * (ti-center) * ti**i for i in range(n)), Q(0)))**2 for ti, wi in zip(t, w)), Q(0))
    check(residual == R, 'complete Schur residual, including cross terms')
    a, b = r.numerator, r.denominator
    Tnext = rows[L][0] + rows[L][1]
    vr = val(R, 2)
    order = Tnext if vr is None else min(Tnext, vr)
    V = order + val(b, 2)
    check(V >= 0, 'integer primitive valuation lower bound')
    # The prefix determines one residue, not an infinite positive integer.
    modulus = 2**max(1, Tnext)
    source = (-sign * F.numerator * pow(F.denominator, -1, modulus)) % modulus
    value = b*source + sign*a
    check(value % 2**V == 0, 'full original-source congruence')
    if seed is not None:
        Y = (multiplier-2)*seed + sign
        check(Y % modulus == source, 'one genuine integer realizes the tested prefix')
        actual = b*Y + sign*a
        check(actual % 2**V == 0, 'actual value has claimed precision')
        if sign == 1:
            check(actual > 0, 'positive root exclusion at original bank')
            check(2**V <= max(Y,1)*(a+b), 'integer height ceiling')
    else:
        actual = None
    rec = dict(name=name, n=n, L=L, center=str(center), V=V,
               residual_order=vr, prefix_precision=Tnext,
               height_bits=bits(a+b), gain_bits=V-bits(a+b),
               numerator_bits=a.bit_length(), denominator_bits=b.bit_length(),
               denominator_prime_order=-val(r, multiplier) if r else 0,
               last_odd_ordinal=rows[L-1][0], first_unused_ordinal=rows[n][0],
               exact_image=[str(b), str(sign*a)], exact_actual_value=None if actual is None else str(actual))
    if center == 0 and all(c == 2**e for s,e,c in rows[:L]):
        check(vr == rows[n][0]+rows[n][1], 'zero-center exact dyadic Vandermonde valuation')
        check(val(r,multiplier) == -rows[L-1][0], 'zero-center full multiplier denominator')
    return rec


def main():
    records = []
    cases = [
        ('ramp', ramp_nodes(50), 3, None, 1),
        ('curved', burst_nodes(50), 3, None, 1),
        ('seed27', orbit_nodes(27,50), 3,27,1),
        ('seed7', orbit_nodes(7,50), 3,7,1),
        ('minus5', orbit_nodes(5,50,3,-1),3,5,-1),
        ('quinary7', orbit_nodes(7,50,5,1),5,7,1),
    ]
    for name, rows, p, seed, sign in cases:
        for n in (1,2,3,4,6):
            for L in (n+1, 2*n+2):
                last = Q(2,p)**rows[L-1][0]
                centers = [('zero',Q(0)),('one',Q(1)),('negative',Q(-1)),
                           ('last',last),('crt_plus',1+last),('crt_minus',1-last)]
                for kind, center in centers:
                    rec = certificate(name, rows, n,L,center,p,seed,sign)
                    rec['center_kind'] = kind
                    records.append(rec)
        chosen = [r for r in records if r['name']==name]
        print(json.dumps(dict(name=name, count=len(chosen),
                         best=max(chosen,key=lambda x:x['gain_bits']) | {'exact_image': 'retained in JSON', 'exact_actual_value':'retained in JSON'})), flush=True)
    OUT.write_text(json.dumps(records, indent=2)+'\n')
    print(f'PASS: {len(records)} exact complete-source positive-moment certificates; output {OUT}')


if __name__ == '__main__':
    main()

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
