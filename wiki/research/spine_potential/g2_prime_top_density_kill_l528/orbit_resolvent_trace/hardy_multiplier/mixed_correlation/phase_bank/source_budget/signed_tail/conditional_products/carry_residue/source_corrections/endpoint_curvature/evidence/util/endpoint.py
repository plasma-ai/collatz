"""Exact first tests of the nonperturbative endpoint-phase expansion.

No numerical quadrature decides a sign. The local sign uses a finite
logarithm expansion with a rational remainder, and phase factorization is
checked with rational Pythagorean points.
"""

from collections import Counter
from fractions import Fraction
from math import comb
from orbit_data import T, orbit, full_pd


def moments(xs, degree):
    terms = Counter({(0, 0): 1})
    out = [1]
    for _ in range(degree):
        nxt = Counter()
        for (t, x), weight in terms.items():
            for j, y in enumerate(xs):
                nxt[t + j, x + y] += weight
        terms = nxt
        out.append(sum((v * v for v in terms.values())))
    return out


def birth_test():
    xs = [9]
    for _ in range(6):
        xs.append(T(xs[-1]))
    old = moments(xs[:4], 4)
    new = moments(xs[:5], 4)
    independent = [
        sum((comb(k, j) ** 2 * old[j] for j in range(k + 1))) for k in range(5)
    ]
    eta = [x - y for x, y in zip(new, independent)]
    if not (eta[1:3] == [0, 0] and eta[3] == 18):
        raise AssertionError('Required check: eta[1:3] == [0, 0] and eta[3] == 18')
    if not all((v >= 0 for v in eta)):
        raise AssertionError('Required check: all((v >= 0 for v in eta))')
    lam = Fraction(1, 4**6)
    lower = lam**3 * eta[3] / 3 - lam**4 * new[4] / 4
    if not lower > 0:
        raise AssertionError('Required check: lower > 0')
    coarse = lam**3 * eta[3] / 3 - lam**4 * 25 * new[3] / 4
    if not coarse > 0:
        raise AssertionError('Required check: coarse > 0')
    full, (K, _) = orbit(9)
    if not (full_pd(full, K, 4) and full_pd(full, K, 6)):
        raise AssertionError(
            'Required check: full_pd(full, K, 4) and full_pd(full, K, 6)'
        )
    window_eta3 = 0
    window_fourth = 0
    for N in [4, 5]:
        a = moments(xs[:N], 4)
        b = moments(xs[: N + 1], 4)
        bar = sum((comb(3, j) ** 2 * a[j] for j in range(4)))
        window_eta3 += b[3] - bar
        window_fourth += b[4]
        if not b[2] == 1 + 4 * a[1] + a[2]:
            raise AssertionError('Required check: b[2] == 1 + 4 * a[1] + a[2]')
    window_lower = lam**3 * window_eta3 / 3 - lam**4 * window_fourth / 4
    if not window_lower > 0:
        raise AssertionError('Required check: window_lower > 0')
    return dict(
        n=9,
        N=4,
        states=xs[:5],
        old_moments=old,
        new_moments=new,
        independent_moments=independent,
        eta=eta,
        lambda_value=str(lam),
        correction_lower=str(lower),
        coarse_lower=str(coarse),
        full_pd_window=[4, 6],
        window_eta3=window_eta3,
        window_fourth=window_fourth,
        window_correction_lower=str(window_lower),
    )


def factors():
    count = 0
    for v in [Fraction(1), Fraction(1, 2), Fraction(1, 3), Fraction(1, 10)]:
        Y = (4 / v - v) / 2
        D = (4 / v + v) / 2
        A = Y + 2
        alpha = 2 / (A + D)
        C = (A + D) / 2
        if not D * D == Y * Y + 4:
            raise AssertionError('Required check: D * D == Y * Y + 4')
        if not C * (1 + alpha * alpha * Y) == A:
            raise AssertionError('Required check: C * (1 + alpha * alpha * Y) == A')
        if not C * alpha == 1:
            raise AssertionError('Required check: C * alpha == 1')
        if not alpha * alpha * Y < Fraction(25, 144):
            raise AssertionError(
                'Required check: alpha * alpha * Y < Fraction(25, 144)'
            )
        if not C > 1 + Y:
            raise AssertionError('Required check: C > 1 + Y')
        count += 1
    return count


def tail_checks():
    largest = Fraction(0)
    total = Fraction(0)
    for N in range(512):
        ell = N.bit_length()
        K = 2 * ell + 6
        tail = Fraction(24, 7 * (K + 1)) * Fraction(5, 12) ** (K + 1)
        allowance = Fraction(1, 32 * (N + 1) ** 2)
        if not tail <= allowance:
            raise AssertionError('Required check: tail <= allowance')
        total += tail
        largest = max(largest, tail / allowance)
    if not total < Fraction(1, 16):
        raise AssertionError('Required check: total < Fraction(1, 16)')
    return dict(cuts=512, largest_ratio=str(largest), proved_infinite_allowance='1/16')
