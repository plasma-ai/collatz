"""Explicit two-function Pade and dyadic-decimation first tests.

No external irrationality theorem is assumed. All assertions are rational
identities or finite comparisons. Numeric log2 is display only.
"""
from local_checks import require
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
import json
HERE = Path(__file__).resolve().parent.parent / 'output'
theta = F(2, 3)
q, r = (theta ** 6, theta ** 3)
x = 4 * theta ** 12

def valuation(a):
    require(a, 'a')
    return (abs(a) & -abs(a)).bit_length() - 1

def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i + j] += v * w
    return c

def evaluate(a, z):
    v = F(0)
    for c in reversed(a):
        v = v * z + c
    return v

def coeff(k, ratio):
    return ratio ** k * q ** (k * (k - 1) // 2)

def source(ds, prec):
    mod = 1 << prec
    D = 0
    s = 0
    for j, d in enumerate(ds):
        D += d
        if D + j >= prec:
            break
        s += (1 << D + j) * pow(3, -D, mod)
    else:
        raise AssertionError('too few source terms')
    return (-1 - s) % mod

def pade(n, m):
    R = [F(1)]
    for k in range(2 * n + 1, 3 * n + 1):
        R = mul(R, [1, -q ** k])
        R = mul(R, [1, -r * q ** k])
    P = [v * q ** (-i * (i + 1) // 2) for i, v in enumerate(R)]
    B = []
    for ratio in (F(1), r):
        a = [sum((P[i] * coeff(k - i, ratio) for i in range(min(k, 2 * n) + 1))) for k in range(3 * n + 2)]
        require(all((v == 0 for v in a[2 * n + 1:3 * n + 1])), 'all((v == 0 for v in a[2 * n + 1:3 * n + 1]))')
        require(a[3 * n + 1] > 0, 'a[3 * n + 1] > 0')
        B.append(a[:2 * n + 1])
    xm = x * q ** m
    U0 = sum((coeff(j, 1) * x ** j for j in range(m)))
    U1 = sum((coeff(j, r) * x ** j for j in range(m)))
    A = q ** (m * (m - 1) // 2) * x ** m
    a = evaluate(P, xm)
    b = a * (1 + theta ** 4 * U0 + 2 * theta ** 9 * U1)
    b += A * (theta ** 4 * evaluate(B[0], xm) + 2 * theta ** 9 * r ** m * evaluate(B[1], xm))
    den = lcm(a.denominator, b.denominator)
    ai, bi = (int(a * den), int(b * den))
    common = gcd(ai, bi)
    ai //= common
    bi //= common
    prec = 1000 + 200 * (n + m) ** 2
    ds = [4]
    for j in range(prec):
        ds.append(ds[-1] + 1 + (j & 1))
        if sum(ds[-2:]) > prec:
            break
    rho = source(ds, prec)
    value = (ai * rho + bi) % (1 << prec)
    nu = valuation(value)
    height = abs(ai) + abs(bi)
    row = dict(n=n, m=m, pair=[str(ai), str(bi)], v2=nu, height_bits=height.bit_length(), margin_floor=nu - height.bit_length(), margin_display=nu - log2(height), root_sign=-(ai > 0) * (bi > 0), full_content=str(common), denominator_bits=den.bit_length())
    require(ai > 0 and bi > 0, 'ai > 0 and bi > 0')
    return row

def decimation():
    ds = [4]
    for i in range(401):
        ds.append(ds[-1] + 1 + (i.bit_count() & 1))
    sums = []
    dsum = 0
    for d in ds:
        dsum += d
        sums.append(dsum)
    for m in range(100):
        t = m.bit_count() & 1
        expect = [12 * m * m + 19 * m + 4, 12 * m * m + 25 * m + 9 + t, 12 * m * m + 31 * m + 16 + t, 12 * m * m + 37 * m + 25]
        require(sums[4 * m:4 * m + 4] == expect, 'sums[4 * m:4 * m + 4] == expect')
        require(sum(ds[4 * m:4 * m + 4]) == 24 * m + 25, 'sum(ds[4 * m:4 * m + 4]) == 24 * m + 25')
    for k in range(200):
        j = k // 2
        eps = (-1) ** (k.bit_count() & 1)
        rhs_sign = (-1) ** (j.bit_count() & 1) * (-1 if k & 1 else 1)
        rhs_exp = 2 * j * (j - 1) + (3 * j if k & 1 else j)
        require(eps == rhs_sign, 'eps == rhs_sign')
        require(k * (k - 1) // 2 == rhs_exp, 'k * (k - 1) // 2 == rhs_exp')
    return dict(tm_four_run_blocks=100, twisted_identity_coefficients=200)

def run_all():
    out = []
    for n in range(1, 7):
        for m in range(0, 2 * n + 1):
            row = pade(n, m)
            out.append(row)
        best = max(out[-(2 * n + 1):], key=lambda v: v['margin_display'])
        print('period2', n, 'best m', best['m'], 'v2', best['v2'], 'height', best['height_bits'], 'margin', best['margin_floor'], flush=True)
    tests = decimation()
    print('decimation', tests, flush=True)
    (HERE / 'repairs.json').write_text(json.dumps(dict(pade=out, decimation=tests), indent=2) + '\n')
