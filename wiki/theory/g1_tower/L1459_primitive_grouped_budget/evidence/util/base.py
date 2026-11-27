"""Exact checks for weighted carry slopes and grouped budgets.

No mathematical assertion depends on the numerical summaries.  All checks
use integers or Fractions; logs only display sizes.  This is author work.
"""

from fractions import Fraction as F
from itertools import product
import math
import random


from tools import Checker


CHECKER = Checker(quiet=True)
COUNT = 0


def ck(value):
    global COUNT
    COUNT += 1
    CHECKER.check(f"exact check {COUNT}", bool(value))
    if not value:
        raise AssertionError(f"exact check {COUNT} failed")


def vp(a, p):
    a = abs(a)
    if not a:
        raise ValueError("valuation of zero is not used")
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def outside(n, q=3):
    n = abs(n)
    return n // 2 ** vp(n, 2) // q ** vp(n, q)


def partitions(n):
    if n == 0:
        yield []
        return
    for p in partitions(n - 1):
        yield p + [[n - 1]]
        for j in range(len(p)):
            yield p[:j] + [p[j] + [n - 1]] + p[j + 1:]


def compose(ds, gaps, q=3, sign=1):
    # Terms are accumulated in chronological order, including the bank.
    coeffs, T = [1], 0
    for d, dn, g in zip(ds, ds[1:], gaps):
        coeffs = [q ** d * x for x in coeffs]
        coeffs.append(sign * (2 ** g - 1) * 2 ** T)
        T += g + dn
    return coeffs, T


def banks(ds, gaps, m0, q=3, sign=1):
    ms = [m0]
    for d, dn, g in zip(ds, ds[1:], gaps):
        z = q ** d * ms[-1] + sign * (2 ** g - 1)
        ck(z % 2 ** (g + dn) == 0)
        mn = z // 2 ** (g + dn)
        ck(mn > 0 and mn % 2 == 1)
        ms.append(mn)
    return ms


def orbit_prefix(ds, gaps, m0, q=3, sign=1):
    numerator = 2 ** ds[0] * m0 - sign
    ck(numerator % (q - 2) == 0)
    x = numerator // (q - 2)
    for j, d in enumerate(ds):
        for _ in range(d):
            ck(x > 0 and x % 2 == 1)
            x = (q * x + sign) // 2
        ck(x > 0 and x % 2 == 0)
        if j < len(gaps):
            for _ in range(gaps[j]):
                ck(x > 0 and x % 2 == 0)
                x //= 2
            ck(x % 2 == 1)


def finite_chain(ds, shift=0):
    gaps = [1] * (len(ds) - 1)
    terms, K = compose(ds, gaps)
    modulus = 2 ** (K + 1)
    m0 = ((2 ** K - sum(terms[1:])) * pow(terms[0], -1, modulus)) % modulus
    m0 += shift * modulus
    ck(m0 > 0 and m0 % 2 == 1)
    ms = banks(ds, gaps, m0)
    orbit_prefix(ds, gaps, m0)
    terms[0] *= m0
    ck(sum(terms) == 2 ** K * ms[-1])
    return terms, K, ms


def exact_budget(terms, p, q=3):
    sums = [sum(terms[i] for i in group) for group in p]
    ck(all(sums))
    return 2 ** min(vp(s, 2) for s in sums) * math.prod(outside(s, q) for s in sums)


def check_grouping(ds, shift):
    terms, K, ms = finite_chain(ds, shift)
    k = len(ds) - 1
    beta = [0]
    for d in ds[1:]:
        beta.append(beta[-1] + d + 1)
    n = 0
    for p in partitions(k + 1):
        n += 1
        star = next(g for g in p if 0 in g)
        top = max(star) - 1
        uncovered = [min(g) - 1 for g in p if 0 not in g and min(g) - 1 > top]
        exponent = sum(ds[:-1]) - sum(ds[j] for j in uncovered)
        b = exact_budget(terms, p)
        ck(b >= outside(ms[0]) * 3 ** exponent)
        j = next((a for a in range(k) if a + 1 not in star), k)
        ck(vp(sum(terms[a] for a in star), 2) == beta[j])
    # Exact prefix restart: j=0 is the separate outside-S boundary case.
    for j in range(k + 1):
        p = [list(range(j + 1))] + [[h] for h in range(j + 1, k + 1)]
        expected = outside(ms[0]) if j == 0 else 2 ** beta[j] * ms[j]
        ck(exact_budget(terms, p) == expected)
    return n


def controls():
    result = []
    for q, sign, d, g, M in [(3, 1, 1, 1, 1), (3, -1, 2, 1, 1), (5, 1, 2, 3, 1)]:
        ds, gaps = [d] * 4, [g] * 3
        ms = banks(ds, gaps, M, q, sign)
        orbit_prefix(ds, gaps, M, q, sign)
        for k in (2, 3):
            terms, K = compose(ds[:k + 1], gaps[:k], q, sign)
            terms[0] *= M
            ck(sum(terms) == 2 ** K * ms[k])
        result.append(dict(q=q, sign=sign, depths=ds, gaps=gaps, banks=ms))
    # The positive-carry lower bound must fail on the 3x-1 control.
    ck(exact_budget([81, -9, -8], [[0, 1, 2]]) == 64)
    ck(64 < 3 ** 4)
    return result


def slope_dominance():
    # a_j is the coefficient of the SAME initial bank M in v_j.
    rng = random.Random(1907)
    result = []
    for name, ds in [
        ("ramp", [4 + j for j in range(40)]),
        ("slow_staircase", [4 + j // 3 for j in range(40)]),
        ("bounded_irregular", [4 + j // 2 + j // 5 for j in range(40)]),
    ]:
        aa, bb, s, t, e = [], [], 0, 0, 0
        for j, d in enumerate(ds):
            aa.append(F(3 ** (s + d - 1), 2 ** t))
            bb.append(F(3 ** (d - 1) * e, 2 ** t))
            if j + 1 < len(ds):
                e = 3 ** d * e + 2 ** t
                s += d
                t += ds[j + 1] + 1
        for i in (0, 4, 12, 24):
            theta = min(ds[i:i + 6])
            R = F(3 ** theta, 2 ** (theta + 1))
            H = (R - 1).numerator // (R - 1).denominator
            ck(H < R - 1)
            ntested = 0
            candidates = product(range(-H, H + 1), repeat=5) if H <= 1 else (
                [rng.randint(-H, H) for _ in range(5)] for _ in range(300)
            )
            for cs in candidates:
                cs = [-sum(cs)] + list(cs)
                if max(map(abs, cs)) > H or not any(cs):
                    continue
                last = max(j for j, c in enumerate(cs) if c)
                U = sum(c * aa[i + j] for j, c in enumerate(cs))
                V = sum(c * bb[i + j] for j, c in enumerate(cs))
                lower = aa[i + last] / (3 ** theta - 2 ** (theta + 1))
                ck(abs(U) >= lower)
                ck(U * (U + V) > 0)  # at the fixed positive rational test bank M=1
                first = min(j for j, c in enumerate(cs) if c)
                deff = min(ds[i + j] + vp(c, 3) for j, c in enumerate(cs) if c)
                keff = min(ds[i + j + 1] + 1 + vp(c, 2) for j, c in enumerate(cs) if c)
                prefix_slope = aa[i + first] / 3 ** (ds[i + first] - 1)
                max_increment = max(b - a for a, b in zip(ds, ds[1:]))
                certificate_ceiling = F(2 ** keff * 3 ** (deff - 1), 1) / abs(U)
                ck(certificate_ceiling <= 2 ** max_increment * 9 ** ds[i + first] / prefix_slope)
                ntested += 1
            lower = aa[i] / 2 ** (theta + 1)
            result.append(dict(tape=name, start=i, theta=theta, H=H,
                               lower_log2=math.log2(lower.numerator) - math.log2(lower.denominator),
                               checked_vectors=ntested))
    return result


def run_checks():
    # Boundary counterexamples to stronger formulations.
    rho = F(21, 5)
    ck((rho - 1) / 16 == F(1, 5))
    ck(vp(rho.numerator, 3) == 1)
    ck((3 * rho + 1) / 4 == F(17, 5))
    # A nonzero carry form whose positive noninteger root passes the weights.
    rho = F(17, 5)
    m1 = (3 * rho + 1) / 8
    m2 = (9 * m1 + 1) / 4
    ck(m1 == F(7, 5) and m2 == rho)
    ck((-5 * rho + 17) / 32 == 0)
    ck(exact_budget([27, 1], [[0], [1]]) == 1)
    ck(1 != 3)  # false restart claim at j=0, m0=3

    rng = random.Random(2401)
    total_partitions = 0
    tapes = 0
    for k in range(1, 6):
        cases = product(range(1, 5), repeat=k + 1) if k <= 2 else (
            [rng.randint(1, 9) for _ in range(k + 1)] for _ in range(12)
        )
        for ds in cases:
            for shift in range(3):
                total_partitions += check_grouping(list(ds), shift)
                tapes += 1

    return dict(chains=tapes, partitions=total_partitions,
                controls=controls(), dominance=slope_dominance())
