#!/usr/bin/env python3
"""Checks for L13546 (a floor for the integer entering a bounded-spread plateau, one even step per block).

Blocks are 1^d 0^(G + b_i) under the shortcut map, G = a - d, with any integer
d + 1 <= a <= floor(d log2 3) - 2; D = 3^d, q = 2^a/D, u = 2^d/D, c = D - 2^d,
c_i = 2^(s_i). The claim itself is about a = d + 1, d >= 12, 64 <= M <= 2^(d/2).
Integers and rationals are exact; logarithms are certified balls.

Checks:

1. Lemma 1.1 at every allowed block length, for d = 7, 8, 9, 12 and windows
   of 8, 12 and 16 blocks: the least follower above 2^8 replays the word; the
   block recursion and y_(i+1) > 2 y_i; the window identity and
   1 - u <= eta_N < 2; and for every convergent and every contact index N:
   I = D^(m+1) (y Q(q) + (1 - u) P(q)) is an integer with
   v2(I) >= a N + mu_N(Q) and |I| < D^(m+1) (y + 2) |Q|_q.
2. Lemma 3.1 on the same windows, for every convergent of degree m >= 1 and
   every N with m < N <= its contact: the identity
   y Q(q) + (1 - u) P(q) = Q(q) c_N q^N y_N - (1 - u)(Q H_N - P)(q), the bound
   |(Q H_N - P)(q)| / (c_N q^N) < 2 m m^(m/2) 2^(rho m^2 + m E+ + Delta) and
   the bound |Q(q)| >= D^(-m) 2^(rho m^2 + m E-).
3. The constants: 2^1584 < 3^1000 < 2^1585; in each of the five ranges
   (M - 1)/2 < 4^H and k > 0.
4. The fifteen polynomials of section 4: Omega(r = 0), Psi(r = 0), Psi(r = 1)
   at B = dM/25 + 1 in each range, expanded in t = d - D_0 and z = M - M_0:
   the constant terms of the table and no negative coefficient.
5. The same two inequalities directly, at B = dM/25 + 1, on a grid of
   (d, M, r) with r in {0, 1/4, 1/2, 3/4, 1}.
6. Three plateaus with d = 12 and M = 64: the least positive follower has
   more than d M / 25 bits (it has more than 800).
7. The older numerical test fails where the claim holds: for d = 48,
   M = 2^24, rho = 0, Delta = 1, B = floor(dM/25), with a = d + 1, the
   threshold of window 0 is 3182757, the last admissible window is 1489063,
   and the condition (F) of L13487 fails.
"""

from __future__ import annotations

import math
import random
import sys
from collections.abc import Callable
from fractions import Fraction

from flint import arb, ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

SEED = 13546


def v2(n: int) -> int:
    """Return the valuation at 2 of a non-zero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def allowed(d: int) -> range:
    """Return the block lengths a with d + 1 <= a <= floor(d log2 3) - 2."""
    return range(d + 1, (3**d).bit_length() - 2)


def realize(d: int, a: int, word: list[int], floor: int = 256) -> list[int] | None:
    """Return the block values of the least follower of the word that is at least floor."""
    c = 3**d - 2**d
    const, length = 0, 0
    for letter in word:
        const = 3**d * const + c * (1 << length)
        length += a + letter
    mod = 1 << length
    y = (-const * pow(3 ** (d * len(word)), -1, mod)) % mod
    while y < floor:
        y += mod
    values, x = [y], y
    for letter in word:
        for _ in range(d):
            if x % 2 == 0:
                return None
            x = (3 * x + 1) // 2
        for _ in range(a - d + letter):
            if x % 2 == 1:
                return None
            x //= 2
        values.append(x)
    return values


def product(qc: list[int], c: list[int], top: int) -> list[int]:
    """Return the coefficients 0..top of Q(z) H(z), reading c beyond its end as 0."""
    return [sum(qc[k] * c[i - k] for k in range(min(i, len(qc) - 1) + 1) if i - k < len(c))
            for i in range(top + 1)]


def degree(poly: list[int]) -> int:
    """Return the degree of a coefficient list, -1 for zero."""
    return max((k for k, value in enumerate(poly) if value), default=-1)


def convergents(c: list[int], n: int) -> list[dict]:
    """Return the convergents of degree m with 2m <= n, each with its contact."""
    out = [{'m': 0, 'Q': [1], 'P': [1]}]
    for m in range(1, n // 2 + 1):
        rows = [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]
        if fmpz_mat(rows).rank() < m:
            continue
        qhat = [(-1) ** k * int(fmpz_mat([[row[j] for j in range(m + 1) if j != k] for row in rows]).det())
                for k in range(m + 1)]
        pc = product(qhat, c, m)
        if fmpz_poly(qhat).gcd(fmpz_poly(pc)).degree() == 0 and max(degree(qhat), degree(pc)) == m:
            out.append({'m': m, 'Q': qhat, 'P': pc})
    for cv in out:
        full = product(cv['Q'], c, n)
        cv['contact'] = next((i for i in range(n + 1) if full[i] != (cv['P'][i] if i < len(cv['P']) else 0)),
                             n + 1)
    return out


def evaluate(poly: list[int], q: Fraction) -> Fraction:
    """Return the value of a polynomial at q."""
    return sum((Fraction(value) * q**k for k, value in enumerate(poly)), Fraction(0))


def below_power(lhs: Fraction, m: int, exponent: Fraction) -> bool:
    """Decide lhs < m^(m/2) 2^exponent exactly, for lhs >= 0."""
    den = exponent.denominator
    left, right = lhs ** (2 * den), Fraction(m ** (m * den))
    shift = 2 * den * exponent
    if shift >= 0:
        right *= 1 << int(shift)
    else:
        left *= 1 << int(-shift)
    return left < right


def words(n: int, rng: random.Random) -> list[list[int]]:
    """Return a few windows of n blocks: constant, alternating, and random."""
    return [[0] * n, [1] * n, [i % 2 for i in range(n)], [rng.randrange(2) for _ in range(n)],
            [rng.randrange(2) for _ in range(n)]]


def check_windows(checker: Checker, quick: bool) -> None:
    """Check the steps of Lemma 1.1 and the two bounds of Lemma 3.1 on real followers."""
    rng = random.Random(SEED)
    orbit, identity, integer, bounds = True, True, True, True
    count = {'windows': 0, 'pairs': 0, 'full': 0, 'lengths': 0, 'forced': 0}
    for d in (7, 9) if quick else (7, 8, 9, 12):
        big_d, c = 3**d, 3**d - 2**d
        for a in allowed(d):
            count['lengths'] += 1
            q, one_u = Fraction(1 << a, big_d), Fraction(c, big_d)
            for n in (8, 12) if quick else (8, 12, 16):
                for word in words(n, rng):
                    y = realize(d, a, word)
                    if y is None:
                        orbit = False
                        continue
                    count['windows'] += 1
                    s = [0]
                    for letter in word:
                        s.append(s[-1] + letter)
                    coef = [1 << value for value in s]
                    orbit = orbit and all((1 << (a + word[i])) * y[i + 1] == big_d * y[i] + c
                                          and y[i + 1] > 2 * y[i] for i in range(n))
                    for big_n in range(1, n + 1):
                        eta = one_u * sum(coef[i] * q**i for i in range(big_n))
                        identity = (identity and y[0] + eta == coef[big_n] * q**big_n * y[big_n]
                                    and one_u <= eta < 2)
                    rho = Fraction(s[n], n)
                    dev = [s[i] - rho * i for i in range(n + 1)]
                    spread = max(dev) - min(dev)
                    for cv in convergents(coef, n):
                        m, qc, pc = cv['m'], cv['Q'], cv['P']
                        q_val, p_val = evaluate(qc, q), evaluate(pc, q)
                        norm = sum(abs(value) * q**k for k, value in enumerate(qc))
                        form = y[0] * q_val + one_u * p_val
                        cleared = big_d ** (m + 1) * form
                        for big_n in range(2 * m + 1, min(cv['contact'], n) + 1):
                            count['pairs'] += 1
                            mu = min(v2(qc[k]) + s[big_n - k] for k in range(len(qc)) if qc[k])
                            integer = (integer and cleared.denominator == 1
                                       and (cleared == 0 or v2(cleared.numerator) >= a * big_n + mu)
                                       and abs(cleared) < big_d ** (m + 1) * (y[0] + 2) * norm)
                        count['forced'] += form == 0
                        if m == 0:
                            continue
                        e_plus, e_minus = max(dev[1:2 * m + 1]), min(dev[1:2 * m + 1])
                        bounds = bounds and q_val != 0 and not below_power(
                            abs(q_val) * big_d**m, 1, rho * m * m + m * e_minus)
                        for big_n in range(m + 1, min(cv['contact'], n) + 1):
                            count['full'] += 1
                            head = product(qc, coef[:big_n], big_n + m)
                            tail = [head[i] - (pc[i] if i < len(pc) else 0) for i in range(big_n + m + 1)]
                            tail_val = evaluate(tail, q)
                            scale = coef[big_n] * q**big_n
                            identity = (identity and not any(tail[:big_n])
                                        and form == q_val * scale * y[big_n] - one_u * tail_val)
                            bounds = bounds and below_power(
                                abs(tail_val) / scale / (2 * m), m, rho * m * m + m * e_plus + spread)
    checker.check(f'Lemma 1.1 at {count["lengths"]} pairs (d, a) with d + 1 <= a <= floor(d log2 3) - 2, on'
                  f' {count["windows"]} windows: the least follower above 2^8 replays its word, the block'
                  ' recursion holds and y_(i+1) > 2 y_i', orbit and count['windows'] >= 50)
    checker.check('the window identity y_0 + eta_N = c_N q^N y_N with 1 - u <= eta_N < 2 at every N, and the'
                  f' identity behind Lemma 3.1 at {count["full"]} pairs (convergent, N); {count["forced"]} of the'
                  ' convergents met are forced', identity)
    checker.check(f'at {count["pairs"]} pairs (convergent, N): I is an integer, v2(I) >= a N + mu_N(Q) when I is'
                  ' not 0, and |I| < D^(m+1) (y + 2) |Q|_q', integer and count['pairs'] > 300)
    checker.check('Lemma 3.1: |(Q H_N - P)(q)| / (c_N q^N) < 2 m m^(m/2) 2^(rho m^2 + m E+ + Delta) and'
                  ' |Q(q)| >= D^(-m) 2^(rho m^2 + m E-), with rho the mean slope of the window',
                  bounds and count['full'] > 500)


RANGES = (
    ('d = 12', 12, 64, lambda d: Fraction(5, 2), (Fraction(5842, 100), Fraction(1815648, 10**5),
                                                 Fraction(21100848, 10**5))),
    ('d = 13', 13, 64, lambda d: Fraction(11, 4), (Fraction(599775, 10**4), Fraction(1520148, 10**5),
                                                  Fraction(23970948, 10**5))),
    ('d >= 14, M < 128', 14, 64, lambda d: Fraction(3), (Fraction(61535, 1000), Fraction(1081832, 10**5),
                                                         Fraction(26698232, 10**5))),
    ('128 <= M < 256', 14, 128, lambda d: Fraction(7, 2), (Fraction(117365, 1000), Fraction(4342464, 10**5),
                                                          Fraction(63877264, 10**5))),
    ('M >= 256', 16, 256, lambda d: d / 4 - Fraction(1, 2), (Fraction(33921, 100), Fraction(118081008, 10**5),
                                                             Fraction(263577408, 10**5))),
)


def omega_psi(d: Fraction, m: Fraction, r: Fraction, h: Fraction) -> tuple[Fraction, Fraction]:
    """Return Omega and Psi of section 4 at B = dM/25 + 1."""
    g_minus = Fraction(584, 1000) * d - 1 - r
    g_plus = Fraction(585, 1000) * d - 1 - r
    k = Fraction(415, 1000) * d + 1 + 2 * r - h
    big_k = d + 2 + r + h
    b = d * m / 25 + 1
    n_b = b + g_plus + Fraction(302, 100)
    return k * (m - 7) / 2 - n_b, k * (b + g_minus * m / 2 - 4 - 2 * h) - big_k * (k + n_b)


def expand(function: Callable[[Fraction, Fraction], Fraction], d0: int, m0: int) -> dict[tuple[int, int], Fraction]:
    """Return the coefficients of t^i z^j of function(d0 + t, m0 + z), of degree 2 in t and 1 in z."""
    columns = []
    for z in (0, 1):
        u, v, w = (function(Fraction(d0 + t), Fraction(m0 + z)) for t in (0, 1, 2))
        second = (w - 2 * v + u) / 2
        columns.append((u, v - u - second, second))
    out = {}
    for i in range(3):
        out[(i, 0)] = columns[0][i]
        out[(i, 1)] = columns[1][i] - columns[0][i]
    return out


def check_inequalities(checker: Checker) -> None:
    """Check the constants, the fifteen polynomials and a direct grid."""
    alpha = 2**1584 < 3**1000 < 2**1585
    heights = True
    for _, d0, m0, height, _ in RANGES:
        tops = {12: (64,), 13: (64, 90)}.get(d0, (127,)) if m0 == 64 else ((255,) if m0 == 128 else ())
        for top in tops:
            # (M - 1)/2 < 4^H, squared to stay rational: ((M - 1)/2)^2 < 16^H = 2^(4H).
            heights = heights and Fraction(top - 1, 2) ** 2 < 2 ** int(4 * height(Fraction(d0)))
        heights = heights and Fraction(415, 1000) * d0 + 1 - height(Fraction(d0)) > 0
    # In the last range (M - 1)/2 < 2^(d/2 - 1) = 4^(d/4 - 1/2) because M <= 2^(d/2).
    checker.check('constants: 2^1584 < 3^1000 < 2^1585; in the ranges with a fixed H, (M - 1)/2 < 4^H at the'
                  ' largest M and k > 0 at the least d', alpha and heights)
    signs, constants, exact = True, True, True
    for _, d0, m0, height, table in RANGES:
        for index, (pick, r) in enumerate(((0, Fraction(0)), (1, Fraction(0)), (1, Fraction(1)))):
            def value(d: Fraction, m: Fraction, pick: int = pick, r: Fraction = r,
                      height: Callable[[Fraction], Fraction] = height) -> Fraction:
                return omega_psi(d, m, r, height(d))[pick]
            coefficients = expand(value, d0, m0)
            signs = signs and all(c >= 0 for c in coefficients.values())
            constants = constants and coefficients[(0, 0)] == table[index]
            rebuilt = sum(c * 5**i * 9**j for (i, j), c in coefficients.items())
            exact = exact and rebuilt == value(Fraction(d0 + 5), Fraction(m0 + 9))
    checker.check('the fifteen polynomials of section 4 in t = d - D_0, z = M - M_0: the constant terms are'
                  ' those of the table, the expansions are exact, and no coefficient is negative',
                  signs and constants and exact)
    good, points = True, 0
    for d in range(12, 80):
        top = math.isqrt(2**d)
        for m in [*range(64, min(top, 300) + 1), min(top, 4000)]:
            if m < 64 or m * m > 2**d:
                continue
            if d == 12:
                h = Fraction(5, 2)
            elif d == 13:
                h = Fraction(11, 4)
            elif m < 128:
                h = Fraction(3)
            elif m < 256:
                h = Fraction(7, 2)
            else:
                h = Fraction(d, 4) - Fraction(1, 2)
            for r in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
                omega, psi = omega_psi(Fraction(d), Fraction(m), r, h)
                points += 1
                good = good and omega >= 0 and psi >= 0
    checker.check(f'Omega >= 0 and Psi >= 0 at B = dM/25 + 1 on {points} points (d, M, r) with 12 <= d < 80',
                  good and points > 10000)


def check_small_plateaus(checker: Checker) -> None:
    """Check the conclusion on three actual plateaus at d = 12, M = 64."""
    d, big_m = 12, 64
    least = 10**9
    for word in ([0] * big_m, [1] * big_m, [i % 2 for i in range(big_m)]):
        values = realize(d, d + 1, word, floor=1)
        least = min(least, values[0].bit_length()) if values else 0
    checker.check(f'three plateaus at d = 12, M = 64 (tapes 0^64, 1^64, (01)^32): the least positive follower'
                  f' has at least {least} bits, above d M / 25 = 30.72', least > 800)


def check_older_test(checker: Checker) -> None:
    """Check that condition (F) of L13487, read at a = d + 1, fails at d = 48, M = 2^24, rho = 0."""
    ctx.prec = 200
    d, big_m, spread = 48, 2**24, 1
    bits = d * big_m // 25
    big_l = d * arb(3).log() / arb(2).log()
    g = big_l - (d + 1)

    def passes(j: int, m: int) -> bool:
        ht = 1 + arb(m) * arb(m).log() / (2 * arb(2).log()) + (m + 1) * spread
        gap = big_l * m - (bits + g * (j + 2 * m + 1) + spread + ht + arb(1) / 50)
        if not (gap > 0 or gap < 0):
            raise ArithmeticError('undecided comparison')
        return bool(gap > 0)

    def increasing(j: int) -> bool:
        # The margin of A(j, m) increases with m up to the top usable degree when
        # L - 2g - spread > (1/2) log2(top + 1) + (1/2) log2 e, since (m + 1) log2(m + 1) - m log2 m
        # is at most log2(m + 1) + log2 e.
        top = (big_m - j - 1) // 2
        slope = big_l - 2 * g - spread - (arb(top + 1).log() + 1) / (2 * arb(2).log())
        return bool(slope > 0)

    def threshold(j: int) -> int | None:
        top = (big_m - j - 1) // 2
        if not passes(j, top):
            return None
        low, high = 1, top
        while low < high:
            middle = (low + high) // 2
            if passes(j, middle):
                high = middle
            else:
                low = middle + 1
        return low

    def admissible(j: int) -> bool:
        beta = threshold(j)
        return beta is not None and 2 * beta + 5 <= big_m - j

    monotone = increasing(0)
    beta_0 = threshold(0)
    low, high = 0, big_m - 8
    while low < high:
        middle = (low + high + 1) // 2
        if admissible(middle):
            low = middle
        else:
            high = middle - 1
    last = low
    edge = admissible(last) and not admissible(last + 1)
    p = last + (big_m - last) // 2
    left = bits - 1 + g * p - spread
    right = 2 + beta_0 * big_l + arb(beta_0) * arb(beta_0).log() / (2 * arb(2).log()) + beta_0 * spread
    fails = bool(left < right)
    millionths = (left - right) * 10**6 / (d * big_m)
    checker.check(f'd = 48, M = 2^24, rho = 0, B = {bits}: the threshold of window 0 is {beta_0}, the last'
                  f' admissible window is {last}, and (F) fails, its two sides differing by between -220 and'
                  ' -219 millionths of d M',
                  monotone and edge and (beta_0, last) == (3182757, 1489063) and fails
                  and bool(millionths > -220) and bool(millionths < -219))


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_windows(checker, args.quick)
    check_inequalities(checker)
    check_small_plateaus(checker)
    check_older_test(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
