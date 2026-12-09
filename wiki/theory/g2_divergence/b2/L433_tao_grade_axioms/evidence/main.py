#!/usr/bin/env python3
"""Evidence for L433 (Tao-grade axioms).

What this checks
----------------
1. The composition algebra (C)/(R): the step-by-step fold of a word
   equals the closed form theta(T^k x) = (3^a theta + R_w(beta))/2^k
   with R_w(beta) = beta sum 3^(a-t) 2^(i_t), on random words at
   several unit betas.
2. Stabilization (S): for words with a >= m ones, theta_m after the
   word equals the value after the suffix starting at the
   (a-m+1)-th one, and is independent of theta_0 -- the
   last-m-blocks identity.
3. Universality and scaling (L1b): F_m^beta = beta F_m^1 pointwise
   on all gap tuples of bounded sum, for several unit betas, and
   the beta = 3 collapse (L1c): F_m^3 lands in 3 Z/3^m always.
4. Unit support (L5): after any word containing a one, theta mod 3
   is a unit, for unit betas and arbitrary theta_0; and the
   post-odd-step value is beta * 2^(-1) mod 3 deterministically.
5. The L3 bracket mechanics: the Abel-summation identity
   logcount(N) = sum count(n)/(n(n+1)) + count(N)/N exactly (as
   rationals) on a synthetic member with nonzero counting error,
   and the tail bound sum n^(-3/2) <= 3 on exact rational partial
   sums.
6. The L2 descent algebra: s/2 + C1 <= s - 1 iff s >= 2 C1 + 2, as
   an integer identity sweep (2 C1 + 2 is exactly the descent
   threshold), plus a synthetic all-even tail driven below
   2 C1 + 1.

Exact integer/rational arithmetic only; no floats. Deterministic
(fixed RNG seeds). Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick), ~0.1 s (default = full; the cost is the
gap-tuple enumeration at the larger gap-sum budget).
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from math import isqrt
from typing import Any

from tools import Checker, evidence_parser

UNIT_BETAS = (1, -1, 5, 7)


def inv_mod(a: Any, mod: Any) -> Any:
    """Compute inv mod."""
    return pow(a, -1, mod)


def fold_word(word: Any, beta: Any) -> Any:
    """Step-by-step fold: (A, R, k) with theta_after = (A theta + R)/2^k, exact integers."""
    A, R, k = 1, 0, 0
    for bit in word:
        if bit == 1:
            A, R = 3 * A, 3 * R + beta * 2**k
        k += 1
    return A, R, k


def closed_form_R(word: Any, beta: Any) -> Any:
    """R_w(beta) per (R): beta sum_{t=1..a} 3^(a-t) 2^(i_t)."""
    ones = [i for i, bit in enumerate(word) if bit == 1]
    a = len(ones)
    return beta * sum(3 ** (a - t) * 2 ** ones[t - 1] for t in range(1, a + 1))


def theta_after(word: Any, beta: Any, theta0: Any, m: Any) -> Any:
    """Theta_m after the word from phase theta0, via the fold (2^{-k} is a unit mod 3^m)."""
    A, R, k = fold_word(word, beta)
    mod = 3**m
    return (A * theta0 + R) * inv_mod(2**k, mod) % mod


def gaps_to_word(gaps: Any) -> Any:
    """Compute gaps to word."""
    word = []
    for g in gaps:
        word.append(1)
        word.extend([0] * (g - 1))
    return word


def F(gaps: Any, beta: Any, m: Any) -> Any:
    """The offset functional F_m^beta on a gap tuple."""
    return theta_after(gaps_to_word(gaps), beta, 0, m)


def all_gap_tuples(m: Any, total_max: Any) -> Any:
    """Compute all gap tuples."""

    def rec(prefix: Any, slots: Any, budget: Any) -> Any:
        if slots == 0:
            yield tuple(prefix)
            return
        for g in range(1, budget - (slots - 1) + 1):
            prefix.append(g)
            yield from rec(prefix, slots - 1, budget - g)
            prefix.pop()

    yield from rec([], m, total_max)


def check_fold(checker: Checker, cases: Any) -> None:
    """Check fold."""
    rng = random.Random(2603)
    ok = True
    for _ in range(cases):
        k = rng.randint(1, 24)
        word = [rng.randint(0, 1) for _ in range(k)]
        a = sum(word)
        for beta in UNIT_BETAS:
            A, R, kk = fold_word(word, beta)
            ok &= 3**a == A and kk == k and closed_form_R(word, beta) == R
    checker.check(
        f'(C)/(R): fold == closed form, {cases} random words x {len(UNIT_BETAS)} betas',
        ok,
    )


def check_stabilization(checker: Checker, cases: Any) -> None:
    """Check stabilization."""
    rng = random.Random(1909)
    ok = True
    for _ in range(cases):
        k = rng.randint(6, 28)
        word = [rng.randint(0, 1) for _ in range(k)]
        a = sum(word)
        if a == 0:
            continue
        m = rng.randint(1, min(a, 8))
        beta = rng.choice(UNIT_BETAS)
        ones = [i for i, bit in enumerate(word) if bit == 1]
        suffix = word[ones[a - m] :]
        ok &= (
            theta_after(word, beta, 0, m)
            == theta_after(word, beta, 17, m)
            == theta_after(suffix, beta, 0, m)
        )
    checker.check(
        f'(S): last-m-blocks value, independent of theta_0 ({cases} random cases)', ok
    )


def check_scaling_collapse(checker: Checker, gap_budget: Any) -> None:
    """Check scaling collapse."""
    ok_scale, ok_collapse = True, True
    for m in (1, 2, 3):
        mod = 3**m
        for gaps in all_gap_tuples(m, gap_budget):
            f1 = F(gaps, 1, m)
            for beta in (-1, 5, 7):
                ok_scale &= F(gaps, beta, m) == beta * f1 % mod
            ok_collapse &= F(gaps, 3, m) % 3 == 0
    checker.check(
        f'(L1b): F_m^beta = beta F_m^1 pointwise (m <= 3, gap-sum '
        f'<= {gap_budget}, beta in -1,5,7)',
        ok_scale,
    )
    checker.check(
        '(L1c): beta = 3 collapse -- F_m^3 lands in 3 Z/3^m always', ok_collapse
    )


def check_unit_support(checker: Checker, cases: Any) -> None:
    """Check unit support."""
    rng = random.Random(112)
    ok_unit, ok_post = True, True
    for _ in range(cases):
        k = rng.randint(1, 20)
        word = [rng.randint(0, 1) for _ in range(k)]
        if sum(word) == 0:
            word[rng.randrange(k)] = 1
        beta = rng.choice(UNIT_BETAS)
        theta0 = rng.randint(-50, 50)
        ok_unit &= theta_after(word, beta, theta0, 1) != 0
        # post-odd-step value: (3 theta0 + beta) 2^(-1) == beta 2^(-1)
        ok_post &= theta_after([1], beta, theta0, 1) == beta * inv_mod(2, 3) % 3
    checker.check(
        f'(L5): theta mod 3 a unit after any word with a one '
        f'({cases} random cases, unit betas)',
        ok_unit,
    )
    checker.check(
        '(L5): post-odd-step phase = beta 2^(-1) mod 3, deterministically', ok_post
    )


def check_abel(checker: Checker, big_n: Any) -> None:
    """Check abel."""
    # Synthetic member: sizes hit every n once except each perfect
    # square is hit twice and the following integer is skipped --
    # count(n) carries a nonzero, bounded error term.
    sizes = []
    n = 1
    while len(sizes) < big_n:
        r = isqrt(n)
        sizes.extend(
            [n, n]
            if r * r == n
            else []
            if isqrt(n - 1) ** 2 == n - 1 and n > 2
            else [n]
        )
        n += 1
    sizes = sizes[:big_n]
    top = max(sizes)
    count = [0] * (top + 1)
    for sz in sizes:
        count[sz] += 1
    for i in range(1, top + 1):
        count[i] += count[i - 1]
    lhs = sum(Fraction(1, sz) for sz in sizes)
    rhs = sum(Fraction(count[i], i * (i + 1)) for i in range(1, top)) + Fraction(
        count[top], top
    )
    checker.check(
        f'(L3): Abel identity logcount = sum count/(n(n+1)) + '
        f'count(N)/N, exact rationals, synthetic member ({big_n} '
        f'points)',
        lhs == rhs,
    )
    # tail bound: rational partial sums of n^(-3/2) stay below 3;
    # n^(-3/2) <= 1/(n floor(sqrt(n))) certified by n floor^2 <= n^2.
    partial, k = Fraction(0), 10**3
    for i in range(1, k + 1):
        partial += Fraction(1, i * isqrt(i))
    checker.check(
        '(L3): certified tail majorant sum 1/(n floor(sqrt n)) < 3 '
        'at 10^3 terms (>= sum n^(-3/2))',
        partial < 3,
    )


def check_descent(checker: Checker) -> None:
    """Check descent."""
    ok_iff = all(
        (2 * (s // 2) + s % 2 == s)  # sanity: integer s
        and ((Fraction(s, 2) + c1 <= s - 1) == (s >= 2 * c1 + 2))
        for c1 in range(1, 30)
        for s in range(1, 200)
    )
    checker.check(
        '(L2): s/2 + C1 <= s - 1 iff s >= 2 C1 + 2 (C1 < 30, s < 200, exact rationals)',
        ok_iff,
    )
    # synthetic all-even tail with worst-case drift s -> s/2 + C1
    # (sizes rounded up) drops below 2 C1 + 2 and stays there
    c1 = 7
    s, steps = 10**9, 0
    while s >= 2 * c1 + 2:
        s = (s + 1) // 2 + c1
        steps += 1
        if not (steps < 100):
            raise AssertionError('check failed: steps < 100')
    ok_tail = s <= 2 * c1 + 1
    for _ in range(10):
        s = (s + 1) // 2 + c1
        ok_tail &= s <= 2 * c1 + 1
    checker.check(
        '(L2): worst-case even tail falls below 2 C1 + 1 and is '
        'trapped (C1 = 7, s_0 = 10^9)',
        ok_tail,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify the load-bearing computations of L433 (Tao-grade '
        'axioms): fold vs closed form, stabilization, beta-scaling '
        'and collapse, unit support, Abel-summation mechanics, '
        'descent algebra.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_fold(checker, 60 if quick else 200)
    check_stabilization(checker, 80 if quick else 300)
    check_scaling_collapse(checker, 10 if quick else 15)
    check_unit_support(checker, 80 if quick else 300)
    check_abel(checker, 300 if quick else 2000)
    check_descent(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
