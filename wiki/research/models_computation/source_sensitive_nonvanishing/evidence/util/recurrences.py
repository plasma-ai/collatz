"""Deterministic recurrences checks; see the evidence index for scope."""
from checks import require
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import random
import math
import flint

def bm(s):
    C, B = ([F(1)], [F(1)])
    L, m, b = (0, 1, F(1))
    for n in range(len(s)):
        d = F(s[n]) + sum((C[i] * s[n - i] for i in range(1, L + 1)))
        if not d:
            m += 1
            continue
        T = C[:]
        coef = d / b
        C += [F(0)] * max(0, m + len(B) - len(C))
        for j, x in enumerate(B):
            C[j + m] -= coef * x
        if 2 * L <= n:
            L = n + 1 - L
            B = T
            b = d
            m = 1
        else:
            m += 1
    require(len(C) <= L + 1, 'recurrences: len(C) <= L + 1')
    C += [F(0)] * (L + 1 - len(C))
    require(all((sum((C[i] * s[n - i] for i in range(L + 1))) == 0 for n in range(L, len(s)))), 'recurrences: all((sum((C[i] * s[n - i] for i in range(L + 1))) == 0 for n in range(L, len(s))))')
    return (L, C)

def cyclotomic(C):
    den = math.lcm(*(x.denominator for x in C))
    pp = flint.fmpz_poly([int(x * den) for x in C[::-1]])
    _, factors = pp.factor()
    fac = [(list(map(int, pol.coeffs())), e) for pol, e in factors]
    bad = []
    for pol, e in factors:
        if pol == flint.fmpz_poly([0, 1]):
            continue
        d = pol.degree()
        cyc = any((pol == flint.fmpz_poly.cyclotomic(n) for n in range(1, 2 * d * d + 1)))
        if not cyc or e != 1:
            bad.append((list(map(int, pol.coeffs())), e))
    return (not bad, fac)

def search():
    ans = []
    for N in (6, 9, 12, 15):
        tested = 0
        hit = None
        for bits in itertools.product((0, 1), repeat=N):
            L, C = bm(bits)
            if not L or 3 * L > N:
                continue
            tested += 1
            good, fac = cyclotomic(C)
            if not good:
                hit = dict(N=N, degree=L, bits=''.join(map(str, bits)), C=[str(x) for x in C], factors=fac)
                break
        ans.append(dict(N=N, tested_low_degree=tested, counterexample=hit))
        print(ans[-1], flush=True)
    return ans

def interleaving():
    rng = random.Random(10896)
    a, b = (61, 67)
    wa = [rng.randrange(2) for _ in range(a)]
    wb = [rng.randrange(2) for _ in range(b)]
    B = 4096
    s = [wa[i // 2 % a] if i % 2 == 0 else wb[i // 2 % b] for i in range(B)]
    s += [rng.randrange(2) for _ in range(9 * B)]
    h = 2 * (a + b)
    P = {0: 1, 2 * a: -1, 2 * b: -1, h: 1}
    require(all((sum((v * s[i + j] for j, v in P.items())) == 0 for i in range(B - h))), 'recurrences: all((sum((v * s[i + j] for j, v in P.items())) == 0 for i in range(B - h)))')
    results = []
    for n in range(256, 1366):
        stop = int(7.5 * n) + 1
        mask = (1 << n) - 1
        win = 0
        for x in s[:n]:
            win = win << 1 | x
        seen = {win}
        good = True
        for i in range(1, stop):
            win = win << 1 & mask | s[i + n - 1]
            if win in seen:
                good = False
                break
            seen.add(win)
        if not good:
            results.append((n, i))
    p, q = (243, 128)
    Gnum = (p ** (2 * a) - q ** (2 * a)) * (p ** (2 * b) - q ** (2 * b))
    Hnum = (p ** (2 * a) + q ** (2 * a)) * (p ** (2 * b) + q ** (2 * b))
    fit = B - h
    require(Gnum > 0 and 106 * Gnum * p ** fit > Hnum * q ** fit, 'recurrences: Gnum > 0 and 106 * Gnum * p ** fit > Hnum * q ** fit')
    ans = dict(period_a=''.join(map(str, wa)), period_b=''.join(map(str, wb)), period=2 * a * b, B=B, degree=h, fit=fit, no_hankel_indices_from=h, no_hankel_indices_through=(B - 1) // 2, tested_window_lengths=[256, 1365], noncollision_failures=results, selector=P, source_height_bound_bits=7 * fit - (math.log2(Hnum) - h * math.log2(q)))
    print('INTERLEAVE', ans, flush=True)
    return ans
