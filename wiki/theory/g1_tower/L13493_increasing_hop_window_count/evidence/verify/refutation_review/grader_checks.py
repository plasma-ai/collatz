#!/usr/bin/env python3
"""Grader's own checks for claim L13493, by primitives the author and the
reviewer did not use. Integer and rational arithmetic only; no logarithm
is evaluated except as a bit length.

1. (G2) per-place profile count, by dynamic programming with cumulative
   sums over the variation budget (not by a binomial formula), for
   n = 2..12, and compared with 2^(23n), where e^16 > 2^23 is certified
   by integers.
2. (3.10) count C(n) < e^(50n) for n = 2..1000000 through crude integer
   upper bounds (ln x <= log2 x < bit length of x, and a product of
   positive integers is below 2 to the sum of their bit lengths) and
   2^(72n), where e^50 > 2^72 is certified by integers.
3. Lemma (I) in a stronger, synthetic form: any matrix Y with
   v2(Y[r][j]) = S^(r)_j, where S^(r)_j = K^(r)_0 + ... + K^(r)_(j-1) and
   every K^(r)_q < K^(s)_q for r < s, has det Y != 0 with v2(det Y) equal
   to the reverse-diagonal sum. Odd parts are arbitrary (random, or all
   1); hop increments are mostly 1, the edge of strictness. The
   determinant is the Leibniz sum over all permutations. Control: with
   one hop length equal, some matrix breaks the conclusion.
4. Section 11 by run-jumping: for every odd y <= Y, the anchors of the
   orbit of y are found by the closed form of an odd run
   (x -> 3^d m - 1) and halving, and every one-hop window with c_0 = 0
   obeying 2 G_0 < 3 d_1 is checked exactly for 2^N < (y + 1)^40, which
   is N < 40 h. Control: the same test with exponent 2 fails somewhere.

Usage: python grader_checks.py [Y]
"""

import itertools
import random
import sys
from fractions import Fraction
from math import comb, factorial


def v2(a: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    a = abs(a)
    return (a & -a).bit_length() - 1


def e_lower(terms: int = 20) -> Fraction:
    """Return a rational lower bound for e (Taylor partial sum)."""
    return sum((Fraction(1, factorial(j)) for j in range(terms)), Fraction(0))


def l1_count_dp(k: int, radius: int) -> int:
    """Count integer vectors in Z^k with sum |delta_j| <= radius, by DP.

    f[v] is the number of vectors of the current length with sum |.| <= v;
    one more coordinate t gives f'(v) = f(v) + 2 sum_(t=1..v) f(v - t).
    """
    f = [1] * (radius + 1)
    for _ in range(k):
        cum, total = [0] * (radius + 1), 0
        for v in range(radius + 1):
            total += f[v]
            cum[v] = total
        f = [f[v] + (2 * cum[v - 1] if v else 0) for v in range(radius + 1)]
    return f[radius]


def leibniz_det(y: list[list[int]]) -> int:
    """Return the determinant as the signed sum over all permutations."""
    n = len(y)
    total = 0
    for perm in itertools.permutations(range(n)):
        sign = 1
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    sign = -sign
        term = sign
        for r in range(n):
            term *= y[r][perm[r]]
        total += term
    return total


def check_profile_count(fails: list) -> None:
    """Part 1: the per-place profile count against e^(16n)."""
    e_lo = e_lower()
    # e^16 > 2^23 because (lower bound of e)^16 > 2^23
    certified = e_lo**16 > 2**23
    worst = Fraction(0)
    ok = certified
    for n in range(2, 13):
        k, radius = n - 1, 7201 * n
        dp = l1_count_dp(k, radius)
        formula = sum(2**j * comb(k, j) * comb(radius, j) for j in range(k + 1))
        count = (2400 * n + 1) * dp
        ok &= dp == formula and count < 2 ** (23 * n)
        worst = max(worst, Fraction(count.bit_length(), n))
    print(f"1. e^16 > 2^23 certified: {certified}; per-place count by DP equals the"
          f" lattice formula and is < 2^(23n) < e^(16n), n = 2..12: {ok};"
          f" max bit length / n = {float(worst):.3f}", flush=True)
    if not ok:
        fails.append("profile count")


def check_theorem_count(fails: list, top: int) -> None:
    """Part 2: C(n) < e^(50n) through integer upper bounds."""
    certified = e_lower() ** 50 > 2**72
    bad, worst = 0, Fraction(0)
    for n in range(2, top + 1):
        b1 = (600 * (n + 1)).bit_length()            # > log2(600(n+1)) >= ln(600(n+1))
        b2 = (200 * (3 * (n + 1)).bit_length()).bit_length()  # > ln(200 ln(3(n+1)))
        # each factor a satisfies a < 2^(a.bit_length()), so
        # C(n) < 10^9 4^n n^14 200^3 b1 b2 < 2^bits
        bits = ((10**9).bit_length() + (2 * n + 1) + 14 * n.bit_length()
                + (200**3).bit_length() + b1.bit_length() + b2.bit_length())
        bad += not bits <= 72 * n
        worst = max(worst, Fraction(bits, n))
    ok = certified and bad == 0
    print(f"2. e^50 > 2^72 certified: {certified}; integer upper bound of C(n) < 2^(72n),"
          f" n = 2..{top}: {bad == 0}; max bound exponent / n = {float(worst):.3f}", flush=True)
    if not ok:
        fails.append("theorem count")


def random_chain_matrix(rng: random.Random, n: int, mode: str, unit: bool) -> tuple:
    """Return (Y, S) for n synthetic windows of k = n - 1 hops."""
    k = n - 1
    rows_k = [[rng.choice((1, 1, 1, 2, 5)) for _ in range(k)]]
    for _ in range(1, n):
        rows_k.append([kk + rng.choice((1, 1, 1, 2, 3)) for kk in rows_k[-1]])
    if mode == "equal":
        r, q = rng.randint(1, n - 1), rng.randint(0, k - 1)
        rows_k[r][q] = rows_k[r - 1][q]
    s_rows = [[sum(row[:j]) for j in range(n)] for row in rows_k]
    y = [[(1 << s) * (1 if unit else 2 * rng.randint(0, 2**12) + 1) for s in srow]
         for srow in s_rows]
    return y, s_rows


def check_independence(fails: list) -> None:
    """Part 3: lemma (I) on synthetic matrices, with a control."""
    rng = random.Random(29112026)
    tried = bad = 0
    for n in range(2, 7):
        for t in range(300 if n < 6 else 120):
            y, s_rows = random_chain_matrix(rng, n, "strict", unit=t % 3 == 0)
            det = leibniz_det(y)
            expect = sum(s_rows[r][n - 1 - r] for r in range(n))
            tried += 1
            bad += not (det != 0 and v2(det) == expect)
    broken = 0
    for n in range(2, 6):
        for t in range(200):
            y, s_rows = random_chain_matrix(rng, n, "equal", unit=t % 2 == 0)
            det = leibniz_det(y)
            expect = sum(s_rows[r][n - 1 - r] for r in range(n))
            broken += det == 0 or v2(det) != expect
    ok = bad == 0 and broken > 0
    print(f"3. strict increase: {tried} synthetic matrices, n = 2..6, det != 0 and"
          f" v2(det) = reverse-diagonal sum: failures {bad};"
          f" control with one equal hop length breaks it in {broken} of 800", flush=True)
    if not ok:
        fails.append("independence")


def check_one_hop(fails: list, top: int) -> None:
    """Part 4: no one-hop window obeying the gap rule has N >= 40 h."""
    windows = violations = 0
    control = False
    for y in range(1, top + 1, 2):
        # anchors (time, depth) of the orbit of y, by run-jumping, until the value 1
        anchors, time, x = [], 0, y
        while True:
            d = v2(x + 1)
            anchors.append((time, d))
            if x == 1:
                break
            x = 3**d * ((x + 1) >> d) - 1   # the closed form of the odd run
            time += d
            while x % 2 == 0:
                x //= 2
                time += 1
        # the next anchor of the cycle {1, 2}; later ones have d_1 = 1 and
        # G_0 >= 3, so they break the gap rule
        anchors.append((time + 2, 1))
        d0 = anchors[0][1]
        bound40, bound2 = (y + 1) ** 40, (y + 1) ** 2
        for c1, d1 in anchors[1:]:
            g = c1 - d0
            if 2 * g < 3 * d1:
                windows += 1
                n_tot = g + d1
                violations += not (1 << n_tot) < bound40
                control |= (1 << n_tot) >= bound2
    ok = windows > 0 and violations == 0 and control
    print(f"4. odd y <= {top}: {windows} one-hop windows with c_0 = 0 obeying the gap"
          f" rule; violations of N < 40 h: {violations}; control (N >= 2 h occurs): {control}")
    if not ok:
        fails.append("one hop")


def main() -> int:
    """Run every check and return the exit status."""
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 200001
    fails: list = []
    check_profile_count(fails)
    check_theorem_count(fails, 10**6)
    check_independence(fails)
    check_one_hop(fails, top)
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
