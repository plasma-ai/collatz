"""Finite tests of reciprocal, packet, quotient, and source-length statements."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import random
from flint import fmpz_mat
from util.common import need, kernel, height, lb, reciprocal, burst


def fib_bound():
    fib = [0, 1]
    for _ in range(100):
        fib.append(sum(fib[-2:]))
    counts = 0
    maxima = [0] * 14
    for tail in product((0, 1), repeat=12):
        v = [1] + list(tail)
        z = reciprocal(v, 14)
        need(z[0] == 1, 'Exact obligation: z[0] == 1')
        for j in range(1, len(z)):
            need(z[j].denominator == 1 and abs(z[j]) <= fib[j], 'Exact obligation: z[j].denominator == 1 and abs(z[j]) <= fib[j]')
            maxima[j] = max(maxima[j], int(abs(z[j])))
        counts += 1
    v = [1] + [int(j % 2 == 1) for j in range(1, 101)]
    z = reciprocal(v)
    need(all((abs(z[j]) == fib[j] for j in range(1, len(z)))), 'Exact obligation: all((abs(z[j]) == fib[j] for j in range(1, len(z))))')
    theta = F(128, 243)
    bound = (1 - theta ** 2) / (1 - theta - theta ** 2)
    need(1 - theta - theta ** 2 > 0, 'Exact obligation: 1 - theta - theta ** 2 > 0')
    need(sum((abs(a) * theta ** j for j, a in enumerate(z))) < bound, 'Exact obligation: sum((abs(a) * theta ** j for j, a in enumerate(z))) < bound')
    return dict(polynomials=counts, inverse_coefficients_checked=14, extrema=maxima, extremal_series='1+X/(1-X^2)', theta=str(theta), weighted_bound=str(bound), log2_bound=lb(bound))

def cf(v):
    """F_i=1+c_i X^h_i/F_(i+1), at the available exact formal precision."""
    v = list(map(F, v))
    need(v[0] == 1, 'Exact obligation: v[0] == 1')
    rec = []
    while len(v) > 1 and any(v[1:]):
        h = next((j for j in range(1, len(v)) if v[j]))
        c = v[h]
        u = [x / c for x in v[h:]]
        nxt = reciprocal(u)
        back = [F(1)] + [F(0)] * (len(v) - 1)
        inv = reciprocal(nxt)
        for j, a in enumerate(inv):
            back[j + h] += c * a
        need(back == v, 'Exact obligation: back == v')
        rec.append(dict(h=h, c=str(c), num=abs(c.numerator), den=c.denominator, next_binary=all((a in (0, 1) for a in nxt)), next_integral=all((a.denominator == 1 for a in nxt)), next_prefix=list(map(str, nxt[:9]))))
        v = nxt
    denom = 1
    cp = F(1)
    for r in rec:
        denom *= r['den']
        cp *= F(r['c'])
    return dict(steps=rec, raw_denominator_charge=str(denom), log2_raw_denominator_charge=lb(denom), signed_pivot_product=str(cp))

def packet_tests():
    rng = random.Random(72619)
    theta = F(128, 243)
    inv_bound = (1 - theta ** 2) / (1 - theta - theta ** 2)
    B = inv_bound / (1 - theta)
    fib = [0, 1]
    for _ in range(121):
        fib.append(sum(fib[-2:]))
    cases = []
    for N in (16, 40, 80, 120):
        L = 3 * N // 4
        for d in (3, N - L):
            c = [1] + [rng.randrange(2) for _ in range(d - 1)] + [1]
            w = [int(0 <= N + 1 - j <= d) * c[N + 1 - j] if 0 <= N + 1 - j <= d else 0 for j in range(1, N + L + 1)]
            T, K = kernel(w, N)
            rows = []
            for h in range(d):
                a = [int(i == h) for i in range(d)]
                for t in range(L):
                    a.append(-sum((c[r] * a[t + r] for r in range(d))))
                a += [0] * (N + 1 - len(a))
                rows.append(a)
            rows += [[int(i == h) for i in range(N + 1)] for h in range(L + d, N + 1)]
            need(len(rows) == len(K) and fmpz_mat(rows).rank() == len(K), 'Exact obligation: len(rows) == len(K) and fmpz_mat(rows).rank() == len(K)')
            need(all((not any(T * fmpz_mat(N + 1, 1, a)) for a in rows)), 'Exact obligation: all((not any(T * fmpz_mat(N + 1, 1, a)) for a in rows))')
            need(all((height(a) <= B for a in rows)), 'Exact obligation: all((height(a) <= B for a in rows))')
            C = list(reversed(c))
            inverse = reciprocal(C, N + 1)
            need(height(inverse) <= inv_bound, 'Exact obligation: height(inverse) <= inv_bound')
            controls = []
            for p, q in ((9, 8), (243, 128), (2187, 2048), (3, 2)):
                beta = F(q, p)
                finite_bound = (1 + sum((fib[j] * beta ** j for j in range(1, N + 1)))) / (1 - beta)
                actual = max((height(a, p, q) for a in rows))
                need(actual <= finite_bound, 'Exact obligation: actual <= finite_bound')
                controls.append(dict(p=p, q=q, log2_max_height=lb(actual), log2_finite_bound=lb(finite_bound)))
            cases.append(dict(N=N, L=L, d=d, c=c, dimK=len(K), log2_max_height=max((lb(height(a)) for a in rows)), uniform_bound=str(B), weight_controls=controls))
    return dict(cases=cases, uniform_bound=str(B), log2_bound=lb(B))

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def form_product(seed, r, m=3):
    n = seed
    ks = []
    es = []
    for _ in range(r):
        n, k, e = burst(n, m, 1)
        ks.append(k)
        es.append(e)
    v0 = ((m - 2) * seed + 1) // 2 ** ks[0]
    V = ((m - 2) * n + 1) // 2 ** vp((m - 2) * n + 1, 2)
    X = m ** sum(ks[:-1]) * v0
    D = sum(ks[1:]) + sum(es[:-1])
    U = [(2 ** es[j] - 1) * 2 ** (sum(ks[1:j + 1]) + sum(es[:j])) * m ** sum(ks[j + 1:-1]) for j in range(r - 1)]
    total = X + sum(U)
    need(vp(total, 2) == D, 'Exact obligation: vp(total, 2) == D')
    fp = F(v0, m ** vp(v0, m) * 2 ** D)
    for e in es[:-1]:
        fp *= F(2 ** e - 1, m ** vp(2 ** e - 1, m))
    actual = F(1)
    for z in [X] + U:
        actual *= F(z, m ** vp(z, m))
    actual /= 2 ** (D + sum((vp(z, 2) for z in U)))
    need(actual == fp, 'Exact obligation: actual == fp')
    bound = F((m - 2) * seed + 1, 2 ** sum(ks))
    need(fp <= bound, 'Exact obligation: fp <= bound')
    for h in range(1, r - 1):
        need(vp(X + sum(U[:h]), 2) == sum(ks[1:h + 1]) + sum(es[:h]), 'Exact obligation: vp(X + sum(U[:h]), 2) == sum(ks[1:h + 1]) + sum(es[:h])')
    return dict(seed=str(seed), r=r, m=m, A=sum(ks), E=sum(es), ks=ks, es=es, log2_product=lb(fp), H_minus_A=lb(bound), primitive_content=str(gcd(X, *U)))
