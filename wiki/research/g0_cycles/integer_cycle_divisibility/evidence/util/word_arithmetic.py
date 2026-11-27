"""Exact rational words, field norms and multiscale presentations. Author probes; no universal exclusion is inferred from samples."""
import argparse
import itertools
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
X = sp.Symbol('X')

def rho(A, qs, multiplier=3):
    K = len(qs)
    return sum((multiplier ** (K - 1 - i) * 2 ** q for i, q in enumerate(qs)))

def orbit(A, qs, multiplier=3, offset=1):
    K = len(qs)
    n = F(offset * rho(A, qs, multiplier), 2 ** A - multiplier ** K)
    out = []
    x = n
    for i in range(A):
        out.append(x)
        if not (x.denominator % 2 and x.numerator % 2 == (i in qs)):
            raise ValueError('Failed exact obligation: x.denominator % 2 and x.numerator % 2 == (i in qs)')
        x = (multiplier * x + offset) / 2 if i in qs else x / 2
    if not x == n:
        raise ValueError('Failed exact obligation: x == n')
    return out

def sfree(n, primes=(2, 3)):
    n = abs(int(n))
    if not n:
        raise ValueError('Failed exact obligation: n')
    for p in primes:
        while n % p == 0:
            n //= p
    return n

def normal(A, K, S):
    t = A - K - 1
    return [(i * A + t) // K - (K - 1 - (i * A + t) % K in S) for i in range(K)]

def multiscale_norm(A, qs, x, y):
    K = len(qs)
    c = K * x + A * y
    if not (c > 0 and math.gcd(x, y) == 1):
        raise ValueError('Failed exact obligation: c > 0 and math.gcd(x, y) == 1')
    ee = [A * (K - 1 - i) + K * q for i, q in enumerate(qs)]
    tt = [e // c for e in ee]
    min2 = min((x * t for t in tt))
    min3 = min((y * t for t in tt))
    coeff = [0] * c
    for e, t in zip(ee, tt):
        coeff[e % c] += 2 ** (x * t - min2) * 3 ** (y * t - min3)
    f = sp.Poly.from_list(coeff[::-1], X)
    val = F(2) ** x * F(3) ** y
    p = sp.Poly(val.denominator * X ** c - val.numerator, X)
    res = sp.resultant(p, f)
    return sfree(res)

def scales(A, K, cap, box):
    return sorted(((K * x + A * y, x, y) for x in range(-box, box + 1) for y in range(-box, box + 1) if math.gcd(x, y) == 1 and 0 < K * x + A * y <= cap))

def probe_scales():
    rng = random.Random(1043)
    rows = []
    for A, K in [(5, 3), (8, 5), (13, 8), (19, 12), (27, 17)]:
        words = [tuple(range(K))]
        words += [tuple(sorted(rng.sample(range(A), K))) for _ in range(4)]
        if (A, K) == (27, 17):
            words.append(tuple(normal(A, K, set(range(4)) | set(range(10, 16)))))
        options = scales(A, K, A, 6)
        for qs in words:
            Ns = [(multiscale_norm(A, qs, x, y), c, x, y) for c, x, y in options]
            D = 2 ** A - 3 ** K
            baseline = multiscale_norm(A, qs, 1, 0)
            best = min(Ns)
            row = dict(A=A, K=K, qs=qs, Delta=D, gcd=math.gcd(D, rho(A, qs)), baseline=baseline, best=best, scale_count=len(Ns), exclusions=sum((n < abs(D) for n, *_ in Ns)))
            rows.append(row)
            print(json.dumps(row), flush=True)
    output_path('multiscale_values.json').write_text(json.dumps(rows, indent=2) + '\n')
    return rows

def probe_noncoprime():
    for A, K in [(6, 4), (10, 6), (12, 6), (14, 8), (15, 9)]:
        D = 2 ** A - 3 ** K
        for qs in itertools.combinations(range(A), K):
            if rho(A, qs) % D == 0:
                continue
            oo = orbit(A, qs)
            eta = [F(0)] * K
            for i, q in enumerate(qs):
                e = A * (K - 1 - i) + K * q
                eta[e % K] += oo[q] * 2 ** (e // K)
            if all((z.denominator & z.denominator - 1 == 0 for z in eta)):
                print(json.dumps(dict(A=A, K=K, qs=qs, Delta=D, n=str(oo[0]), eta=list(map(str, eta)))))
                break

def probe_control():
    for start, b, d in [(1, 3, 1), (-1, 3, 1), (-5, 3, 1), (-17, 3, 1), (5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1), (1, 3, 5), (19, 3, 5), (23, 3, 5), (187, 3, 5)]:
        oo = []
        n = start
        while n not in oo:
            oo.append(n)
            n = (b * n + d) // 2 if n % 2 else n // 2
            if not len(oo) < 1000:
                raise ValueError('Failed exact obligation: len(oo) < 1000')
        if not n == start:
            raise ValueError('Failed exact obligation: n == start')
        qs = [i for i, n in enumerate(oo) if n % 2]
        if not list(map(F, oo)) == orbit(len(oo), qs, b, d):
            raise ValueError('Failed exact obligation: list(map(F, oo)) == orbit(len(oo), qs, b, d)')
        print(json.dumps(dict(start=start, multiplier=b, offset=d, orbit=oo, A=len(oo), K=len(qs), qs=qs)))

def probe_false_norm_converse():
    checked = 0
    for A in range(5, 21):
        for K in range(A // 2 + 1, A):
            D = 2 ** A - 3 ** K
            if D <= 1 or math.gcd(A, K) != 1:
                continue
            for qs in itertools.combinations(range(A), K):
                if qs[0] != 0:
                    break
                N = multiscale_norm(A, qs, 1, 0)
                checked += 1
                if N % D == 0 and rho(A, qs) % D:
                    print(json.dumps(dict(checked=checked, A=A, K=K, qs=qs, Delta=D, rho=rho(A, qs), norm=N, n=str(F(rho(A, qs), D)))))
                    return
    print(json.dumps(dict(checked=checked, witness=None)))

def probe_head_zero():
    for A in range(5, 17):
        for K in range(A // 2 + 1, A):
            D = 2 ** A - 3 ** K
            if D <= 1 or math.gcd(A, K) != 1:
                continue
            C = [A * i // K for i in range(K)]
            rs = [A * i % K for i in range(K)]
            for qs in itertools.combinations(range(A), K):
                if qs[0] != 0:
                    break
                ar = [F(0)] * K
                for i in range(K):
                    ar[rs[i]] = F(2) ** (qs[i] - C[i])
                br = [2 * ar[0] - ar[-1]] + [2 * (ar[r] - ar[r - 1]) for r in range(1, K)]
                den = max((b.denominator for b in br))
                br = [int(b * den) for b in br]
                by_i = [br[r] for r in rs]
                head = F(br[0])
                for j in range(1, K - 1):
                    head += F(by_i[j] * 2 ** C[j], 3 ** j)
                    Q = -head / 3
                    if by_i[j] and Q.denominator == 1 and Q:
                        I = sum((by_i[i] * 3 ** (K - 1 - i) * 2 ** C[i] for i in range(K)))
                        if I == int(Q) * D:
                            continue
                        print(json.dumps(dict(A=A, K=K, qs=qs, Delta=D, coefficients_by_i=by_i, C=C, first_zero_cut=j, Q=int(Q), I=I, actual_n=str(F(rho(A, qs), D)))))
                        return
    print('No local zero bracket found.')

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
