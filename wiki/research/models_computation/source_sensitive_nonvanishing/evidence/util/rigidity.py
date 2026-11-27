"""Deterministic rigidity checks; see the evidence index for scope."""
from checks import require
import json
import math
from pathlib import Path
import random
import flint
from recurrences import bm
from cyclotomic import homogeneous
from fixtures import native_ok, history, Rstar
BASE = Path(__file__).resolve().parents[1] / 'output'
CHARTS = ((243, 128), (9, 8), (2187, 2048))
X = flint.fmpz_poly([0, 1])

def binary_prefix(num, den, cap):
    g = num.gcd(den)
    num = num // g
    den = den // g
    if den[0] == -1:
        num = -num
        den = -den
    require(den[0] == 1, 'rigidity: den[0] == 1')
    cc = [(i, int(den[i])) for i in range(1, den.degree() + 1) if den[i]]
    out = []
    for n in range(cap):
        v = int(num[n]) - sum((c * out[n - i] for i, c in cc if i <= n))
        if v not in (0, 1):
            return (out, v, num, den)
        out.append(v)
    return (out, None, num, den)

def roots_unity(P):
    fs = P.factor()[1]
    ok = True
    for f, e in fs:
        d = f.degree()
        if not any((f == flint.fmpz_poly.cyclotomic(n) for n in range(1, 2 * d * d + 1))):
            ok = False
    return (ok, [(list(map(int, f.coeffs())), e) for f, e in fs])

def source_replay(eps, c):
    p, q = (243, 128)
    B = len(eps)
    h = len(c) - 1
    J = B - h
    E = 0
    mod = 1
    for e in eps:
        E = p * E + (9 - e) * mod
        mod *= q
    t0 = E * pow(p ** B, -1, mod) % mod
    if t0 == 0:
        t0 = mod
    ts = [t0]
    for e in eps:
        z = p * ts[-1] - (9 - e)
        require(z % q == 0, 'rigidity: z % q == 0')
        ts.append(z // q)
    require(native_ok(t0, [9 - e for e in eps]), 'rigidity: native_ok(t0, [9 - e for e in eps])')
    ys = [115 * t - 9 for t in ts]
    NN = sum((c[i] * ys[i] for i in range(h + 1)))
    require(NN != 0 and NN % q ** J == 0, 'rigidity: NN != 0 and NN % q ** J == 0')
    A = homogeneous(c, p, q)
    By = q ** h * NN - A * ys[0]
    An = 115 * A
    Bn = 251 * A + 36 * By
    n = 36 * t0 - 5
    require(An * n + Bn == 36 * q ** h * NN, 'rigidity: An * n + Bn == 36 * q ** h * NN')
    g = math.gcd(An, Bn)
    v2 = (g & -g).bit_length() - 1
    V = 7 * B + 2 - v2
    require((An * n + Bn) // g % 2 ** V == 0, 'rigidity: (An * n + Bn) // g % 2 ** V == 0')
    Hnum = homogeneous(list(map(abs, c)), p, q)
    require(q ** B <= (ys[0] + 1) * Hnum, 'rigidity: q ** B <= (ys[0] + 1) * Hnum')
    depth, sw, root = history(ts[-1])
    return dict(t0=str(t0), source_bits=t0.bit_length(), root=str(root), depth=depth, switches=sw, Rstar=Rstar(ts[-1]), N=str(NN), h=h, J=J, content=str(g), primitive_precision=V, source_lower_bits=7 * J - math.log2(Hnum) + 7 * h)

def semigroup():
    out = []
    for a, b in ((8, 9), (11, 13), (31, 37), (61, 67)):
        den = (1 - X ** a) * (1 - X ** b)
        bits, bad, num, Q = binary_prefix(flint.fmpz_poly([1]), den, a * b + 1)
        h, C = bm(bits[:2 * (a + b)])
        require(len(bits) == a * b and bad == 2 and (h == a + b), 'rigidity: len(bits) == a * b and bad == 2 and (h == a + b)')
        require([int(v) for v in C] == list(map(int, den.coeffs())), 'rigidity: [int(v) for v in C] == list(map(int, den.coeffs()))')
        c = list(map(int, den.coeffs()))[::-1]
        require(all((sum((c[i] * bits[n + i] for i in range(h + 1))) == 0 for n in range(len(bits) - h))), 'rigidity: all((sum((c[i] * bits[n + i] for i in range(h + 1))) == 0 for n in range(len(bits) - h)))')
        row = dict(a=a, b=b, degree=h, binary_length=len(bits), first_nonbinary=bad, R4_counterexample=len(bits) >= 4 * h, factors=roots_unity(Q)[1], charts=[])
        for p, q in CHARTS:
            ev = homogeneous(c, p, q)
            HH = sum(map(abs, c))
            B = len(bits)
            useful = p ** B * abs(ev) > HH * q ** B * p ** h
            row['charts'].append(dict(p=p, q=q, useful=useful, log_ratio=(B - h) * math.log(p / q) + math.log(abs(ev)) - h * math.log(q) - math.log(HH)))
        if a == 8:
            row['native_source'] = source_replay(bits, c)
        out.append(row)
        print('SEMIGROUP', row, flush=True)
    return out

def transformed_noncyclotomic():
    base = [int(c) for c in '010001001010110']
    h, C = bm(base)
    Q = flint.fmpz_poly([int(c) for c in C])
    num = flint.fmpz_poly([sum((int(C[i]) * base[n - i] for i in range(n + 1))) for n in range(h)])
    rng = random.Random(10901)
    out = []
    best = (0, None)
    tested = 0
    counter = None
    for k in range(1, 5):
        for _ in range(2000):
            den = Q
            nu = num
            factors = []
            for j in range(k):
                a = rng.randrange(1, 36)
                sgn = rng.choice((-1, 1))
                typ = rng.choice(('num', 'den'))
                F = 1 + sgn * X ** a
                if typ == 'num':
                    nu *= F
                else:
                    den *= F
                factors.append((typ, sgn, a))
            bits, bad, nu, den = binary_prefix(nu, den, 1000)
            h = max(den.degree(), nu.degree() + 1)
            if not h:
                continue
            tested += 1
            ratio = len(bits) / h
            if ratio > best[0]:
                best = (ratio, dict(h=h, binary_length=len(bits), factors=factors, numerator=list(map(int, nu.coeffs())), denominator=list(map(int, den.coeffs()))))
            if len(bits) >= 4 * h and (not roots_unity(den)[0]):
                counter = best[1]
                break
        if counter:
            break
    ans = dict(tested=tested, best_ratio=best[0], best=best[1], R4u_counterexample=counter)
    print('TRANSFORM', ans, flush=True)
    return ans
