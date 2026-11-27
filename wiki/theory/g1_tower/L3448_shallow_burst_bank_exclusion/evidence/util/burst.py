"""Exact first test: rational compression of actual depth-two burst words.

Deep depths 15*i+3, with 7*i copies of (depth 2, gap 1) after deep i.
Every gap is 1.  No integer realization is assumed.  Phi is the exact
original-bank series; (1-2*X**2)*Phi becomes two quadratic ladders.
All arithmetic and cancellation checks below are exact.
"""

import json
import math
import sys
import time
from flint import fmpq


def choose2(k):
    return k * (k - 1) // 2


def v2(z):
    z = abs(int(z))
    check('z', z)
    return (z & -z).bit_length() - 1


def valuation(z):
    return v2(z.p) - v2(z.q)


def compressed_check(N=12):
    phi = {}
    e = G = 0
    deep = []
    for i in range(N + 1):
        if i:
            e += 15 * i + 3
        deep.append((e, G))
        check('e == 29 * choose2(i) + 18 * i', e == 29 * choose2(i) + 18 * i)
        check('G == 7 * choose2(i) + i', G == 7 * choose2(i) + i)
        phi[e] = 1 << G
        G += 1
        if i < N:
            for _ in range(7 * i):
                e += 2
                phi[e] = 1 << G
                G += 1
    psi = dict(phi)
    for k, c in phi.items():
        psi[k + 2] = psi.get(k + 2, 0) - 2 * c
    psi = {k: c for k, c in psi.items() if c}
    expected = {0: 1}
    for i in range(1, N + 1):
        e, G = deep[i]
        expected[e] = 1 << G
        expected[e - (15 * i + 3) + 2] = -(1 << G)
    e, G = deep[-1]
    expected[e + 2] = -(1 << G + 1)
    check('psi == expected', psi == expected)
    x = fmpq(2, 3)
    compressed_value = sum((fmpq(c) * x**k for k, c in psi.items()))
    raw_value = sum((fmpq(c) * x**k for k, c in phi.items()))
    check('compressed_value == raw_value / 9', compressed_value == raw_value / 9)
    endpoint_free = compressed_value + (1 << G + 1) * x ** (e + 2)
    check('0 < endpoint_free <= 1', 0 < endpoint_free <= 1)
    r = fmpq(2**36, 3**29)
    a = fmpq(2**19, 3**18)
    b = fmpq(2**4, 3**3)
    for i in range(1, N + 1):
        degree, gaps = deep[i]
        compressed_term = (1 << gaps) * (x**degree - x ** (degree - 15 * i - 1))
        check(
            'compressed_term == (a ** i - fmpq(3, 2) * b ** i) * r ** choose2(i)',
            compressed_term == (a**i - fmpq(3, 2) * b**i) * r ** choose2(i),
        )
        clearance = 3 * (15 * (i + 1) + 3) - 2 * (1 + 21 * i)
        check('clearance == 3 * i + 52', clearance == 3 * i + 52)
        check('clearance > 4', clearance > 4)
        check(
            'clearance - 5 * (15 * i + 3) == 37 - 72 * i < 0',
            clearance - 5 * (15 * i + 3) == 37 - 72 * i < 0,
        )
    return dict(
        test='compression',
        blocks=N,
        raw_terms=len(phi),
        compressed_terms=len(psi),
        max_degree=e + 2,
    )


def run(n):
    start = time.monotonic()
    m = 4 * n
    L = m + n
    H = choose2(m - 1) + n * (n + 1)
    J = choose2(L) - n * (n + 1)
    V = 29 * H + 18 * (m - 1)
    exact_e = 36 * J + 35 * n - 1
    check('H == 9 * n * n - 5 * n + 1', H == 9 * n * n - 5 * n + 1)
    check('V == 261 * n * n - 73 * n + 11', V == 261 * n * n - 73 * n + 11)
    check('exact_e == 414 * n * n - 91 * n - 1', exact_e == 414 * n * n - 91 * n - 1)
    r = fmpq(2**36, 3**29)
    a = fmpq(2**19, 3**18)
    b = fmpq(2**4, 3**3)
    c = fmpq(3, 2)
    check('0 < r < fmpq(1, 512)', 0 < r < fmpq(1, 512))
    check('0 < a < b < 1', 0 < a < b < 1)
    rp = [r**k for k in range(L + 1)]
    S = [fmpq(1)]
    for k in range(m, L):
        for z in (a, b):
            root = z * rp[k]
            out = S + [fmpq(0)]
            for j in range(1, len(out)):
                out[j] -= root * S[j - 1]
            S = out
    Q = [S[j] / r ** choose2(j + 1) for j in range(2 * n + 1)]
    coeffs = [fmpq(1)] + [(a**i - c * b**i) * r ** choose2(i) for i in range(1, L + 2)]
    conv = [
        sum((Q[j] * coeffs[i - j] for j in range(min(i, 2 * n) + 1)))
        for i in range(L + 2)
    ]
    P = conv[:m]
    check(
        'all((conv[i] == 0 for i in range(m, L)))',
        all((conv[i] == 0 for i in range(m, L))),
    )
    check('conv[L] != 0', conv[L] != 0)
    check('valuation(conv[L]) == exact_e', valuation(conv[L]) == exact_e)
    check('valuation(conv[L + 1]) > exact_e', valuation(conv[L + 1]) > exact_e)
    K = 3**V
    ip = [z * K for z in P]
    iq = [z * K for z in Q]
    check('all((z.q == 1 for z in ip + iq))', all((z.q == 1 for z in ip + iq)))
    p, q = (sum(P), sum(Q))
    check('0 < p < 2 and 0 < q < 2', 0 < p < 2 and 0 < q < 2)
    check(
        'sum((abs(z) for z in Q[1:])) < fmpq(1, 65536)',
        sum((abs(z) for z in Q[1:])) < fmpq(1, 65536),
    )
    check('int(sum(ip) + 3 * sum(iq)) > 0', int(sum(ip) + 3 * sum(iq)) > 0)
    max_bits = max((abs(int(z)).bit_length() for z in ip + iq))
    return dict(
        test='gaussian',
        n=n,
        m=m,
        L=L,
        H=H,
        J=J,
        denominator_3_exponent=V,
        exact_error_valuation=exact_e,
        coefficient_bits=max_bits,
        P_sign=1,
        Q_sign=1,
        norm_margin=round(exact_e - V * math.log2(3), 6),
        paid_margin_M1=round(exact_e - V * math.log2(3) - 3, 6),
        seconds=round(time.monotonic() - start, 3),
    )


def bounds_check():
    check('2 ** 46 > 3 ** 29', 2**46 > 3**29)
    for n in range(1, 26):
        m = 4 * n
        H = choose2(m - 1) + n * (n + 1)
        roots = [k for k in range(m, m + n) for _ in (0, 1)]
        for i in range(m):
            for j in range(min(i, 2 * n) + 1):
                least = choose2(i) + sum(roots[:j]) - i * j
                greatest = (
                    choose2(i) + sum(roots[len(roots) - j :]) - i * j
                    if j
                    else choose2(i)
                )
                check('0 <= least <= greatest <= H', 0 <= least <= greatest <= H)
    for multiplier, toll_sign, depth, gap in [
        (3, 1, 1, 1),
        (3, -1, 2, 1),
        (5, 1, 2, 3),
    ]:
        x = fmpq(2, multiplier)
        factor = 1 - 2**gap * x**depth
        phi = (2**gap - 1) / factor
        bank = -toll_sign * phi / multiplier**depth
        check('bank == 1', bank == 1)
        check(
            '2 ** gap - 1 + toll_sign * multiplier ** depth * factor == 0',
            2**gap - 1 + toll_sign * multiplier**depth * factor == 0,
        )
        if toll_sign == 1:
            check('factor < 0', factor < 0)
        else:
            check('factor == fmpq(1, 9)', factor == fmpq(1, 9))
    return dict(
        test='all_order_formula_checks',
        n_through=25,
        positive_leading_comparison='2^46 > 3^29',
        controls='passed',
    )


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
