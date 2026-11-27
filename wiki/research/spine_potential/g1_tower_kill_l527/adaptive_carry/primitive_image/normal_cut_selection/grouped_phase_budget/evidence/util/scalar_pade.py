"""Test the smaller scalar Pade repair at the original seed.

Period-2 theta combinations and the exact four-run Thue--Morse decomposition
are sampled at their actual rational parameters. Full affine gcd is removed.
"""
from local_checks import require
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
from flint import fmpq_mat
import json
HERE = Path(__file__).resolve().parent.parent / 'output'
t = F(2, 3)

def fval2(v):
    require(v, 'v')
    n, d = (v.numerator, v.denominator)
    return (abs(n) & -abs(n)).bit_length() - (d & -d).bit_length()

def source(name, prec):
    mod = 1 << prec
    d = 4
    D = 0
    j = 0
    s = 0
    while True:
        D += d
        if D + j >= prec:
            break
        s += (1 << D + j) * pow(3, -D, mod)
        d += 1 + (j.bit_count() & 1 if name == 'tm' else j & 1)
        j += 1
    return (-1 - s) % mod

def evaluate(a, x):
    v = F(0)
    for c in reversed(a):
        v = v * x + c
    return v

def certificate(name, n, m):
    if name == 'period2':
        Q, x = (t ** 6, 4 * t ** 12)

        def w(k):
            return t ** 4 + 2 * t ** 9 * t ** (3 * k)
    else:
        Q, x = (t ** 24, 16 * t ** 31)

        def w(k):
            digit = k.bit_count() & 1
            return t ** 4 + 2 * t ** (9 + digit + 6 * k) + 4 * t ** (16 + digit + 12 * k) + 8 * t ** (25 + 18 * k)
    coeff = [w(m + k) * Q ** (k * (k - 1) // 2) for k in range(2 * n + 3)]
    mat = fmpq_mat([[str(coeff[k - i]) for i in range(1, n + 1)] for k in range(n + 1, 2 * n + 1)])
    rhs = fmpq_mat([[str(-coeff[k])] for k in range(n + 1, 2 * n + 1)])
    sol = mat.solve(rhs)
    P = [F(1)] + [F(str(sol[i, 0])) for i in range(n)]
    conv = [sum((P[i] * coeff[k - i] for i in range(min(k, n) + 1))) for k in range(2 * n + 3)]
    require(all((c == 0 for c in conv[n + 1:2 * n + 1])), 'all((c == 0 for c in conv[n + 1:2 * n + 1]))')
    B = conv[:n + 1]
    xm = x * Q ** m
    A = x ** m * Q ** (m * (m - 1) // 2)
    prefix = sum((w(k) * x ** k * Q ** (k * (k - 1) // 2) for k in range(m)))
    a = evaluate(P, xm)
    b = a * (1 + prefix) + A * evaluate(B, xm)
    den = lcm(a.denominator, b.denominator)
    ai, bi = (int(a * den), int(b * den))
    common = gcd(ai, bi)
    ai, bi = (ai // common, bi // common)
    prec = 500 + 40 * (n + m + 2) ** 2
    rho = source(name, prec)
    value = (ai * rho + bi) % (1 << prec)
    require(value, 'value')
    nu = (value & -value).bit_length() - 1
    height = abs(ai) + abs(bi)
    require(gcd(ai, bi) == 1, 'gcd(ai, bi) == 1')
    row = dict(name=name, n=n, m=m, precision=nu, height_bits=height.bit_length(), margin_floor=nu - height.bit_length(), margin_display=nu - log2(height), pair=[str(ai), str(bi)], full_content=str(common), root_sign=-((ai > 0) - (ai < 0)) * ((bi > 0) - (bi < 0)))
    return row

def run_all():
    allrows = []
    for name in ('period2', 'tm'):
        for n in range(1, 9):
            rows = [certificate(name, n, m) for m in (0, 1, 2, 4, 8)]
            allrows.extend(rows)
            best = max(rows, key=lambda z: z['margin_display'])
            print(name, n, 'best m', best['m'], 'precision', best['precision'], 'height', best['height_bits'], 'margin', best['margin_floor'], 'root sign', best['root_sign'], flush=True)
    (HERE / 'scalar_pade.json').write_text(json.dumps(allrows, indent=2) + '\n')
