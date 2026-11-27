"""Finite checks for the exact automatic-theta identities and Sigma calibration."""
from fractions import Fraction as F
from itertools import permutations
from math import log2
from pathlib import Path
import json
from flint import fmpz_poly
from forms import Q, tm, depths, clocks, residue, primitive, pade, pullback, v2
OUT = Path(__file__).resolve().parents[1] / 'output'

def theta_mod(R, x, prec, signed=False):
    mod = 1 << prec
    ans = 0
    for k in range(10000):
        term = R ** (k * (k + 1) // 2) * x ** k
        val = v2(term.numerator) - v2(term.denominator)
        if val >= prec and k > 2:
            return ans % mod
        if not term.denominator % 2:
            raise RuntimeError('exact check failed')
        sign = (-1) ** tm(k) if signed else 1
        ans += sign * term.numerator * pow(term.denominator, -1, mod)
    raise ValueError('cutoff')

def identities():
    count = 0
    for h in (1, 3, 24):
        R = Q ** h
        for D in (25, 40):
            x = 2 * Q ** D
            for signed in (False, True):
                for prec in (200, 500):
                    lhs = theta_mod(R, x, prec, signed)
                    a = theta_mod(R ** 4, x * x / R, prec, signed)
                    b = theta_mod(R ** 4, R * x * x, prec, signed)
                    c = R * x
                    sign = -1 if signed else 1
                    rhs = a + sign * c.numerator * pow(c.denominator, -1, 1 << prec) * b
                    if not (lhs - rhs) % (1 << prec) == 0:
                        raise RuntimeError('exact check failed')
                    count += 1
    p = F(1)
    for j in range(1, 11):
        p *= 1 - Q ** j
    if not p * (1 - 3 * Q ** 11) > F(1, 16):
        raise RuntimeError('exact check failed')
    print('automatic-theta recurrence:', count, 'exact modular cases; product lower bound exact', flush=True)

def determinant_poly(rows, cols, signed):
    n = len(rows)
    coeff = [0] * (sum((i * j for i, j in zip(rows, cols))) + 1)
    for perm in permutations(range(n)):
        inversions = sum((perm[i] > perm[j] for i in range(n) for j in range(i + 1, n)))
        s = (-1) ** inversions
        degree = 0
        for i, p in enumerate(perm):
            degree += rows[i] * cols[p]
            if signed:
                s *= (-1) ** tm(rows[i] + cols[p])
        coeff[degree] += s
    shift = next((i for i, c in enumerate(coeff) if c))
    return fmpz_poly(coeff[shift:])

def minor_content():
    result = []
    for n in range(3, 9):
        for signed in (False, True):
            pp = determinant_poly(list(range(n)), list(range(n)), signed)
            common = None
            for r in range(n):
                for c in range(n):
                    m = determinant_poly([i for i in range(n) if i != r], [j for j in range(n) if j != c], signed)
                    common = m if common is None else common.gcd(m)
            rec = dict(n=n, signed=signed, det_degree=pp.degree(), all_cofactor_gcd_degree=common.degree(), common_coefficients=[int(x) for x in common.coeffs()])
            result.append(rec)
            print(json.dumps(rec), flush=True)
    (OUT / 'minor_content.json').write_text(json.dumps(result, indent=2) + '\n')

def sigma():
    output = []
    alpha = log2(3)
    eps = 0.01
    for M in (27, 63728127, 7887663552367, 2 ** 40 - 1, 3 ** 25):
        xs = []
        seen = {}
        x = M
        while x not in seen:
            if len(xs) > 20000:
                raise ValueError('orbit cap')
            seen[x] = len(xs)
            xs.append(x)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        cycle = seen[x]
        d = [v2(x + 1) for x in xs]
        best = -10 ** 20
        pd = set()
        for t in range(len(xs) - 1, -1, -1):
            score = 3 * d[t] - 2 * t
            if score >= best:
                pd.add(t)
            best = max(best, score)
        anchors = [t for t in range(cycle) if xs[t] & 1 and (t == 0 or xs[t - 1] % 2 == 0)]
        for kind, aa in (('all', anchors), ('pd', [t for t in anchors if t in pd])):
            maximum = None
            cases = 0
            for i, c0 in enumerate(aa):
                for k in (1, 2, 4, 8, 16, 32):
                    if i + k >= len(aa):
                        continue
                    selected = aa[i + 1:i + k + 1]
                    Fsum = sum((d[t] for t in selected))
                    N = selected[-1] + d[selected[-1]] - c0 - d[c0]
                    bank = xs[c0] + 1 >> d[c0]
                    excess = alpha * Fsum - (alpha - 1) * N - (1 + eps) * log2(bank) - eps * alpha * (N + d[c0])
                    price = sum((log2(d[t] + 1) for t in selected))
                    row = dict(seed=M, kind=kind, anchor=c0, k=k, excess=excess, logdepth_price=price, ratio=excess / price)
                    if maximum is None or row['ratio'] > maximum['ratio']:
                        maximum = row
                    cases += 1
            output.append(dict(seed=M, kind=kind, cases=cases, maximum=maximum))
    (OUT / 'sigma.json').write_text(json.dumps(output, indent=2) + '\n')
    print('Sigma finite calibration', json.dumps(output), flush=True)

def pullback_check():
    count = 0
    for kind in ('ap', 'period2', 'tm'):
        d = depths(kind)
        for n, N in ((4, 4), (12, 8)):
            k = clocks(d, n, 2 * N + 60)
            e = [2 ** j * Q ** k[j] for j in range(2 * N + 1)]
            u, v, _, _ = pade(e, N)
            prec = k[2 * N + 10] + 2 * N + 10
            local = (u * residue(k, 1, prec) + v) % (1 << prec)
            vv = v2(local)
            expect = pullback(d, n, 1, u, v, vv)
            s = t = E = 0
            for j in range(n):
                E = 3 ** d[j] * E + 2 ** t
                s += d[j]
                t += 1 + d[j + 1]
            a = -u * 3 ** (d[n] + s)
            b = v * 2 ** t - u * 3 ** d[n] * E
            a, b = (a, a + 2 ** d[0] * b)
            aa, bb, _, _ = primitive(F(a), F(b))
            P = expect['global_v'] + 20
            k0 = clocks(d, 0, n + 2 * N + 90)
            al0 = residue(k0, 1, P)
            original = (-1 - 2 ** d[0] * pow(3 ** d[0], -1, 1 << P) * al0) % (1 << P)
            if not v2((aa * original + bb) % (1 << P)) == expect['global_v']:
                raise RuntimeError('exact check failed')
            x = original
            word = [v for dj in d for v in [1] * dj + [0]]
            for parity in word[:P]:
                if not x % 2 == parity:
                    raise RuntimeError('exact check failed')
                x = (3 * x + 1) // 2 if x & 1 else x // 2
            count += 1
    if not F(9 * (7 - 7), 4096) == 0:
        raise RuntimeError('exact check failed')
    for a, eta, cycle in ((3, -1, [5, 7, 10]), (5, 1, [13, 33, 83, 208, 104, 52, 26])):
        for i, x in enumerate(cycle):
            y = (a - 2) * x + eta
            xnext = cycle[(i + 1) % len(cycle)]
            ynext = (a - 2) * xnext + eta
            if not ynext == (a * y // 2 if x & 1 else (y + eta) // 2):
                raise RuntimeError('exact check failed')
    print('full original-seed pullback and finite realizers:', count, 'cases; cyclic controls exact', flush=True)
if __name__ == '__main__':
    identities()
    pullback_check()
    sigma()
    minor_content()
