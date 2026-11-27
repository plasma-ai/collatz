"""Nonlinear source polynomials on irregular run words, exact first test.

F_j(M)=3^sigma_j M+tau_j = 2^N_(j+1) m_(j+1).
P_n(M)=det(F_(i+j)(M)). Min-plus assignment gives a rigorous binary
valuation lower bound; common coefficient gcd is paid in full. Same-sign
coefficients certify nonvanishing for every positive M. Mixed signs are
reported, never silently certified.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction as F
import json, math, sys
from hankel_pade import schedules, v2int
sys.set_int_max_str_digits(0)

def det(a):
    a = [row[:] for row in a]
    n = len(a)
    prev = 1
    sign = 1
    for k in range(n - 1):
        if not a[k][k]:
            pos = next((j for j in range(k + 1, n) if a[j][k]), None)
            if pos is None:
                return 0
            a[k], a[pos] = (a[pos], a[k])
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                require(num % prev == 0, 'nonlinear_hankel: num % prev == 0')
                a[i][j] = num // prev
        prev = pivot
    return sign * a[-1][-1]

def interpolate(vals):
    diff = vals[:]
    d = []
    while diff:
        d.append(diff[0])
        diff = [b - a for a, b in zip(diff, diff[1:])]
    P = [F(0)] * len(vals)
    prod = [F(1)]
    for k, dk in enumerate(d):
        for j, x in enumerate(prod):
            P[j] += dk * x / math.factorial(k)
        new = [F(0)] * (len(prod) + 1)
        for j, x in enumerate(prod):
            new[j] -= k * x
            new[j + 1] += x
        prod = new
    require(all((x.denominator == 1 for x in P)), 'nonlinear_hankel: all((x.denominator == 1 for x in P))')
    return [int(x) for x in P]

def assignment(V, n):
    dp = {0: (0, 1)}
    for i in range(n):
        nx = {}
        for mask, (cost, count) in dp.items():
            for j in range(n):
                if mask >> j & 1:
                    continue
                z = mask | 1 << j
                c = cost + V[i + j]
                old = nx.get(z)
                if old is None or c < old[0]:
                    nx[z] = (c, count)
                elif c == old[0]:
                    nx[z] = (c, count + old[1])
        dp = nx
    return dp[(1 << n) - 1]

def test(runs, n):
    d0 = runs[0]
    sig = 0
    tau = 0
    AA = []
    BB = []
    V = []
    for j in range(2 * n - 1):
        d = runs[j]
        sig += d
        tau = 3 ** d * tau + (1 << j + sig - d0)
        AA.append(3 ** sig)
        BB.append(tau)
        V.append(j + 1 + sig + runs[j + 1] - d0)
    vals = [det([[AA[i + j] * x + BB[i + j] for j in range(n)] for i in range(n)]) for x in range(n + 1)]
    pp = interpolate(vals)
    g = math.gcd(*pp)
    if not g:
        return {'identically_zero': True}
    P = [x // g for x in pp]
    degree = max((i for i, x in enumerate(P) if x))
    require(sum((P[i] * (n + 2) ** i for i in range(len(P)))) * g == det([[AA[i + j] * (n + 2) + BB[i + j] for j in range(n)] for i in range(n)]), 'nonlinear_hankel: sum((P[i] * (n + 2) ** i for i in range(len(P)))) * g == det([[AA[i + j] * (n + 2) + BB[i + j] for j in range(n)] for i in range(n)])')
    v, count = assignment(V, n)
    vp = v - v2int(g)
    H = sum(map(abs, P))
    signs = {1 if x > 0 else -1 for x in P if x}
    g2 = g >> v2int(g)
    g3 = 0
    while g2 % 3 == 0:
        g2 //= 3
        g3 += 1
    return {'degree': degree, 'nonvanishing_positive_M': len(signs) == 1, 'v2_lower': vp, 'min_assignment_count': count, 'log2_L1_height': round(math.log2(H), 3), 'margin_per_degree': round((vp - math.log2(H)) / max(degree, 1), 3), 'content_out6_bits': g2.bit_length(), 'coefficients': [str(x) for x in P]}

def main():
    sch = schedules(T=600)
    out = []
    for name in ('AP slope 1', 'Sturmian slope 3/2', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        for n in (2, 3, 4, 5, 6, 8, 10, 12):
            row = {'schedule': name, 'n': n, **test(sch[name], n)}
            out.append(row)
            print(name, n, {k: row.get(k) for k in ('degree', 'nonvanishing_positive_M', 'margin_per_degree', 'content_out6_bits', 'min_assignment_count')}, flush=True)
            (OUT / 'nonlinear_hankel.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
