#!/usr/bin/env python3
"""Exact checks of the proof of L13567 on the least violations for K = 1, 2 and on pairs of orbits.

Clauses (a) and (b) are about a least K-violation. One exists for K = 1 and
for K = 2, and clause (a) is checked on both; clause (b) asks K >= 7, where
no violation is known, so its two steps are checked apart from it. Clause
(c) is checked on every pair of small starts. Clause (d) says nothing unless
the first orbit has few even terms for its length, which no small start
has, so the run checks the lemmas behind it and its first inequality, and
no instance of its conclusion. All arithmetic is exact.

Checks:

1. The least K-violation, found by going through the charges Q in order
   and, for each start n < 2^(Q-1), the times t with C(n, t) = Q: it is
   (4, 5, 1) for K = 1 and (14, 29, 27) for K = 2, and for K = 2 a direct
   search of every n < 2^13 and t <= 200 gives the same triple. On both:
   t = K Q + 1, every i < t has i <= K C(n, i), and the last K terms are
   odd. The run prints that K = 3 has no violation of charge at most 19
   (16 with --quick).
2. Section 2, first step: for every n < 2^14 (n < 2^10 with --quick) the
   first run of odd terms has length at most b(n), and the second, after
   the first block of even terms, has length below 2 b(n).
3. Section 2, second step: for all starts n, m < 2^6 and 0 <= j' <= j <= 5,
   if T^(j'+i)(m) and T^(j+i)(n) have the same parity for 0 <= i < 6 + j,
   then T^(j')(m) = T^j(n). The run prints how many such agreements it met.
4. Clause (c): the recurrence (3.1) at every step and the inequality (3.2)
   for every N <= 48, for all pairs n, m <= 150 (60 with --quick).
5. Section 4 and the first part of clause (d), for all pairs
   n != m <= 300 (120 with --quick), the pairs (n, n + 2^k) with n <= 300
   and 8 <= k <= 20, and every N <= 48 up to which the even counts differ
   by at most one and the orbits do not meet: the common steps with both
   terms odd and L_i = 0 are consecutive; the number A of the other
   common steps with both terms odd is at least 5 (N - b(n))/8 - P; and
   16 log2 h_N >= 5 (N - b(n)) - 48 P. The run prints how many cases had
   a zero.
6. With even counts two apart the zeros need not be in one run: the
   orbits of 331 and 330 have L_i = 0 at i = 1, with shifted terms 498
   and 166, and at i = 8, with 36 and 108, and a payment between.
7. Constants: (3/2)^5 < 2^3, 9/4 > 2, 25 < 32, and
   1024 (1 + b + e) - 5 b - 48 (2 e + 1) = 976 + 1019 b + 928 e for
   b, e <= 30.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/main.py

Runtime: about 4 seconds.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(n: int, length: int) -> list[int]:
    """Return n, T(n), ..., T^length(n)."""
    out = [n]
    for _ in range(length):
        out.append(step(out[-1]))
    return out


def even_counts(terms: list[int]) -> list[int]:
    """Return E_0, ..., E_length for the given terms."""
    out = [0]
    for term in terms[:-1]:
        out.append(out[-1] + (term % 2 == 0))
    return out


def charge(n: int, t: int) -> int:
    """Return C(n, t) = 1 + b(n) + E_t(n)."""
    return 1 + n.bit_length() + even_counts(orbit(n, t))[t]


def least_violation(factor: int, top: int) -> tuple[int, int, int] | None:
    """Return the least triple (C(n, t), t, n) with t > factor * C(n, t) and charge at most top."""
    for total in range(2, top + 1):
        best = None
        for n in range(1, 2 ** (total - 1)):
            allowed = total - 1 - n.bit_length()
            x, seen, i, previous = n, 0, 0, -1
            while i <= factor * total + 1:
                if x % 2 == 0:
                    if seen == allowed:
                        break
                    seen += 1
                    previous = i
                x = step(x)
                i += 1
            if i > factor * total:
                candidate = (total, max(factor * total + 1, previous + 1), n)
                best = candidate if best is None else min(best, candidate)
        if best is not None:
            return best
    return None


def check_least(checker: Checker, top: int) -> None:
    """Check clause (a) on the least violations for K = 1 and K = 2."""
    found = {factor: least_violation(factor, 15) for factor in (1, 2)}
    good = found == {1: (4, 5, 1), 2: (14, 29, 27)}
    direct = None
    for n in range(1, 2**13):
        counts = even_counts(orbit(n, 200))
        for t in range(201):
            total = 1 + n.bit_length() + counts[t]
            if t > 2 * total and (direct is None or (total, t, n) < direct):
                direct = (total, t, n)
    good = good and direct == found[2] and charge(27, 29) == 14
    for factor, (total, t, n) in found.items():
        counts = even_counts(orbit(n, t))
        good = good and t == factor * total + 1 and total == 1 + n.bit_length() + counts[t]
        good = good and all(i <= factor * (1 + n.bit_length() + counts[i]) for i in range(t))
        good = good and counts[t - factor] == counts[t]
    print(f'  least violations: K = 1: {found[1]}, K = 2: {found[2]}')
    print(f'  K = 3: violation of charge at most {top}: {least_violation(3, top)}')
    checker.check(
        'clause (a): the least violations are (4, 5, 1) for K = 1 and (14, 29, 27) for K = 2, the second also'
        ' by a direct search; on both t = K Q + 1, i <= K C(n, i) for i < t, and the last K terms are odd',
        good,
    )


def check_runs(checker: Checker, top: int) -> None:
    """Check the bounds for the first two runs of odd terms."""
    good = True
    for n in range(1, top):
        terms = orbit(n, 4 * n.bit_length() + 8)
        i = 0
        while terms[i] % 2:
            i += 1
        first = i
        while terms[i] % 2 == 0:
            i += 1
        start = i
        while terms[i] % 2:
            i += 1
        good = good and first <= n.bit_length() and i - start < 2 * n.bit_length()
    checker.check(
        f'section 2: for every n < {top} the first run of odd terms has length at most b(n) and the second'
        ' has length below 2 b(n)',
        good,
    )


def check_rigid(checker: Checker) -> None:
    """Check that a common word of 6 + j letters fixes the term."""
    good = True
    met = 0
    words: dict[tuple[int, int], tuple[int, list[int]]] = {}
    for n in range(1, 64):
        terms = orbit(n, 16)
        for j in range(6):
            words[n, j] = (terms[j], [term % 2 for term in terms[j : j + 11]])
    for n in range(1, 64):
        for j in range(6):
            term, word = words[n, j]
            for m in range(1, 64):
                for other in range(j + 1):
                    term_m, word_m = words[m, other]
                    if word[: 6 + j] == word_m[: 6 + j]:
                        met += 1
                        good = good and term == term_m
    print(f'  agreements of 6 + j letters met: {met}')
    checker.check(
        'section 2: for n, m < 2^6 and j\' <= j <= 5, a common word of 6 + j letters from T^(j\')(m) and T^j(n)'
        ' forces T^(j\')(m) = T^j(n)',
        good and met > 0,
    )


def differences(n: int, m: int, length: int) -> tuple[list[int], list[int], list[int], list[int]]:
    """Return L_i, d_i for i <= length and the payment marks p_i, q_i for i < length."""
    first, second = orbit(n, length), orbit(m, length)
    e, f = even_counts(first), even_counts(second)
    values = []
    for i in range(length + 1):
        low = min(e[i], f[i])
        values.append(3 ** (e[i] - low) * (first[i] + 1) - 3 ** (f[i] - low) * (second[i] + 1))
    gaps = [f[i] - e[i] for i in range(length + 1)]
    return values, gaps, [1 - x % 2 for x in first[:-1]], [1 - x % 2 for x in second[:-1]]


def check_product(checker: Checker, top: int) -> None:
    """Check (3.1) and (3.2) on every pair of starts up to top."""
    good = True
    length = 48
    for n in range(1, top + 1):
        e = even_counts(orbit(n, length))
        for m in range(1, top + 1):
            values, gaps, p, q = differences(n, m, length)
            f = [e[i] + gaps[i] for i in range(length + 1)]
            cost = Fraction(1)
            for i in range(length):
                low, nxt = min(e[i], f[i]), min(e[i + 1], f[i + 1])
                good = good and 2 * 3 ** (nxt - low) * values[i + 1] == 3 * (
                    values[i] + p[i] * 3 ** (e[i] - low) - q[i] * 3 ** (f[i] - low)
                )
                if p[i] + q[i]:
                    cost *= 2 + 3 ** abs(gaps[i])
                elif values[i]:
                    cost *= Fraction(2, 3)
                good = good and max(1, abs(values[0])) <= cost * max(1, abs(values[i + 1]))
    checker.check(f'clause (c): (3.1) at every step and (3.2) for every N <= 48, for all n, m <= {top}', good)


def check_zeros(checker: Checker, top: int) -> None:
    """Check section 4 and the first inequality of clause (d)."""
    good = True
    cases = 0
    with_zero = 0
    length = 48
    pairs = [(n, m) for n in range(1, top + 1) for m in range(1, top + 1) if n != m]
    pairs += [(n, n + 2**k) for n in range(1, top + 1) for k in range(8, 21)]
    for n, m in pairs:
        values, gaps, p, q = differences(n, m, length)
        first, second = orbit(n, length), orbit(m, length)
        bits = n.bit_length()
        zeros: list[int] = []
        paid = 0
        moving = 0
        for size in range(length + 1):
            if abs(gaps[size]) > 1 or first[size] == second[size]:
                break
            if size:
                i = size - 1
                if p[i] + q[i]:
                    paid += 1
                elif values[i] == 0:
                    zeros.append(i)
                else:
                    moving += 1
            cases += 1
            with_zero += bool(zeros)
            good = good and (not zeros or zeros[-1] - zeros[0] == len(zeros) - 1)
            good = good and 8 * moving >= 5 * (size - bits) - 8 * paid
            height = max(1, abs(values[size]))
            exponent = 5 * (size - bits) - 48 * paid
            good = good and (exponent <= 0 or height**16 >= 2**exponent)
    print(f'  cases checked: {cases}; with a zero at a common step of odd terms: {with_zero}')
    checker.check(
        f'section 4 and clause (d), pairs up to {top} and (n, n + 2^k): the zeros at common steps of odd terms'
        ' are consecutive, A >= 5 (N - b(n))/8 - P, and 16 log2 h_N >= 5 (N - b(n)) - 48 P',
        good and with_zero > 0,
    )


def check_example(checker: Checker) -> None:
    """Check the pair 331, 330 and the constants."""
    values, gaps, p, q = differences(331, 330, 9)
    first, second = orbit(331, 9), orbit(330, 9)
    checker.check(
        'the orbits of 331 and 330: L_1 = 0 with shifted terms 498, 166; L_8 = 0 with 36, 108; the even counts'
        ' differ by two between, and a step between is a payment',
        values[1] == 0
        and (first[1] + 1, second[1] + 1) == (498, 166)
        and values[8] == 0
        and (first[8] + 1, second[8] + 1) == (36, 108)
        and max(abs(gap) for gap in gaps[1:9]) == 2
        and any(p[i] + q[i] for i in range(1, 8))
        and all(first[i] != second[i] for i in range(10)),
    )
    checker.check(
        'constants: (3/2)^5 < 2^3; 9/4 > 2; 25 < 32; 1024 (1 + b + e) - 5 b - 48 (2 e + 1) = 976 + 1019 b +'
        ' 928 e for b, e <= 30',
        3**5 < 2**8
        and Fraction(9, 4) > 2
        and 5**2 < 2**5
        and all(
            1024 * (1 + b + e) - 5 * b - 48 * (2 * e + 1) == 976 + 1019 * b + 928 * e
            for b in range(31)
            for e in range(31)
        ),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_least(checker, 16 if args.quick else 19)
    check_runs(checker, 2**10 if args.quick else 2**14)
    check_rigid(checker)
    check_product(checker, 60 if args.quick else 150)
    check_zeros(checker, 120 if args.quick else 300)
    check_example(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
