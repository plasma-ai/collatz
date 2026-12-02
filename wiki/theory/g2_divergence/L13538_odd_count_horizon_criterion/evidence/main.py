#!/usr/bin/env python3
"""Checks for L13538 (odd counts at a horizon past the descent time).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n. a_q(n) is
the number of odd terms among the first q terms of the orbit of n.
kappa = 1/(2 - log2 3), D(z) = log2((1 + z)/2). The first allowance is
(3/5)(L - 1) log2 z - L D(z); the second is
(kappa + (3/5)(L - 2 kappa)) log2 z - L D(z); the floor of clause (c) is
L (log2 z - D(z)) - kappa log2 z.

Checks:

1. The constants, in ball arithmetic at 200 bits: kappa = 2.40942...;
   1 + kappa log2 3 = 2 kappa; 2 kappa = 4.81884...;
   kappa + (3/5)(5 - 2 kappa) = 2.51811... > 2.51; the second allowance at
   (z, L) = (17/16, 6) is 0.00635..., above 1/256, and the floor of clause
   (c) there is 0.0476...; the first allowance at
   (3419/2000, 21) is 0.0843...; and at five pairs (z, L) with
   L > 2 kappa the floor minus the second allowance equals
   (2/5)(L - 2 kappa) log2 z, the floor minus the first equals
   ((2/5) L + 3/5 - kappa) log2 z, and both are positive.
2. Exact integers: 22^3 < 32 * 7^3, so log2(22/7) < 5/3; and
   3419^144 * 4000^252 > 2 * 5419^252 * 2000^144, which is z^144 > 2 m^252
   at z = 3419/2000, m = (1 + z)/2, so that the first allowance at the
   horizon 21 is above 1/12.
3. The floor 7 and the residues. The integers 1 to 6 reach 1. For every
   start below 20000, after the first odd term no term is divisible by 3.
4. The size inequality. For every 7 <= y < 20000 and every r up to the
   first time the orbit of y goes below 7 (at most 200 steps): with a'
   odd terms among the first r, T^r(y) 2^r 7^a' <= y 22^a' and
   5 a' >= 3 (r - log2 y), the second checked as 2^(5 a') y^3 >= 2^(3 r)
   when the first holds.
5. The lift. For 1 <= n < 600, 0 <= s <= 9 and -4 <= K <= 4:
   T^s(n + 2^s K) = T^s(n) + 3^(a_s(n)) K, and the first s terms of the two
   orbits have the same parities.
6. The run. For 1 <= r <= 12 and every w = -1 modulo 2^r with |w| < 2^15:
   the terms w, T(w), ..., T^(r-1)(w) are odd.
7. The family of clause (c) at one small size, as an illustration: among
   the odd starts of 18 bits, the largest set that shares the time s = 60,
   the value y = T^s(n) and the count a_s(n) is found; for the K of the
   proof at q = 110, every start n + 2^s K of the set has
   a_q = a + q - s odd terms among its first q, and all lie in one set of
   2^18 consecutive positive integers.

What the run cannot show: clauses (a) and (b) rest on a count of
predecessors whose constant is 1/2^(2^(2^163)), and no computation reaches
it; the typical path that the second cases and clause (c) use is asymptotic
and is not tested here. Check 7 is one small instance of the construction,
not of its count. The program reads no input and writes no file. Exit status
0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13538_odd_count_horizon_criterion/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys
from collections import Counter

from flint import arb, ctx

from tools import Checker, evidence_parser


def shortcut(x: int) -> int:
    """Return the shortcut map at x."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def odd_count(x: int, steps: int) -> tuple[int, int]:
    """Return the number of odd terms among the first steps terms, and the term after them."""
    count = 0
    for _ in range(steps):
        count += x & 1
        x = shortcut(x)
    return count, x


def check_constants(checker: Checker) -> None:
    """Check the constants of the claim in ball arithmetic."""
    ctx.prec = 200
    ln2 = arb(2).log()
    beta = arb(3).log() / ln2
    kappa = 1 / (2 - beta)

    def log2(value: arb) -> arb:
        return value.log() / ln2

    def first(z: arb, horizon: arb) -> arb:
        return arb(3) / 5 * (horizon - 1) * log2(z) - horizon * log2((1 + z) / 2)

    def second(z: arb, horizon: arb) -> arb:
        return (kappa + arb(3) / 5 * (horizon - 2 * kappa)) * log2(z) - horizon * log2((1 + z) / 2)

    def floor(z: arb, horizon: arb) -> arb:
        return horizon * (log2(z) - log2((1 + z) / 2)) - kappa * log2(z)

    checker.check(
        'kappa = 1/(2 - log2 3) = 2.40942..., 1 + kappa log2 3 = 2 kappa = 4.81884...',
        bool(abs(kappa - arb('2.40942')) < arb('1e-5'))
        and bool(abs(1 + kappa * beta - 2 * kappa) < arb('1e-40'))
        and bool(abs(2 * kappa - arb('4.81884')) < arb('1e-5')),
    )
    tail = kappa + arb(3) / 5 * (5 - 2 * kappa)
    checker.check(
        'kappa + (3/5)(5 - 2 kappa) = 2.51811... > 2.51',
        bool(tail > arb('2.51811')) and bool(tail < arb('2.51812')) and bool(tail > arb('2.51')),
    )
    at_six = second(arb(17) / 16, arb(6))
    floor_six = floor(arb(17) / 16, arb(6))
    checker.check(
        'at (17/16, 6): the second allowance is 0.00635..., above 1/256, and the floor is 0.0476...',
        bool(at_six > arb('0.00635')) and bool(at_six < arb('0.00636')) and bool(at_six > arb(1) / 256)
        and bool(floor_six > arb('0.0476')) and bool(floor_six < arb('0.0477')),
    )
    at_21 = first(arb(3419) / 2000, arb(21))
    checker.check(
        'the first allowance at (3419/2000, 21) is 0.0843..., above 1/20',
        bool(abs(at_21 - arb('0.0843')) < arb('1e-4')) and bool(at_21 > arb(1) / 20),
    )
    good = True
    for z_text, horizon_text in (('17/16', '6'), ('8/5', '5'), ('3419/2000', '21'), ('4/3', '7'), ('101/100', '49/10')):
        top, bottom = z_text.split('/')
        z = arb(int(top)) / int(bottom)
        parts = horizon_text.split('/')
        horizon = arb(int(parts[0])) / (int(parts[1]) if len(parts) > 1 else 1)
        gap_second = floor(z, horizon) - second(z, horizon)
        gap_first = floor(z, horizon) - first(z, horizon)
        good = (good and bool(horizon > 2 * kappa)
                and bool(abs(gap_second - arb(2) / 5 * (horizon - 2 * kappa) * log2(z)) < arb('1e-40'))
                and bool(abs(gap_first - (arb(2) / 5 * horizon + arb(3) / 5 - kappa) * log2(z)) < arb('1e-40'))
                and bool(gap_second > 0) and bool(gap_first > 0))
    checker.check(
        'at five pairs (z, L) past 2 kappa: the floor exceeds the two allowances by the stated amounts,'
        ' both positive',
        good,
    )


def check_integers(checker: Checker) -> None:
    """Check the two exact inequalities."""
    checker.check('22^3 < 32 * 7^3, so log2(22/7) < 5/3', 22**3 < 32 * 7**3)
    checker.check(
        '3419^144 * 4000^252 > 2 * 5419^252 * 2000^144, so 12 log2 z - 21 D(z) > 1/12 at z = 3419/2000',
        3419**144 * 4000**252 > 2 * 5419**252 * 2000**144,
    )


def check_floor_and_residues(checker: Checker) -> None:
    """Check that 1 to 6 reach 1 and that orbits leave the multiples of 3."""
    reach = True
    for start in range(1, 7):
        value, steps = start, 0
        while value != 1 and steps < 20:
            value, steps = shortcut(value), steps + 1
        reach = reach and value == 1
    checker.check('the integers 1 to 6 reach 1', reach)
    good = True
    for start in range(1, 20000):
        value, seen_odd = start, False
        for _ in range(60):
            if seen_odd and value % 3 == 0:
                good = False
            seen_odd = seen_odd or value % 2 == 1
            value = shortcut(value)
    checker.check('below 20000: after the first odd term no term is divisible by 3', good)


def check_size(checker: Checker) -> None:
    """Check the size inequality (1) of the proof on every start below 20000."""
    good, cases = True, 0
    for start in range(7, 20000):
        value, odd = start, 0
        for r in range(1, 201):
            if value < 7:
                break
            odd += value & 1
            value = shortcut(value)
            cases += 1
            good = good and value * 2**r * 7**odd <= start * 22**odd
            good = good and (value < 1 or 2 ** (5 * odd) * start**3 >= 2 ** (3 * r))
    checker.check(
        f'{cases} pairs (y, r) with terms at least 7: T^r(y) 2^r 7^a <= y 22^a and 5 a >= 3 (r - log2 y)',
        good and cases > 100000,
    )


def check_lift(checker: Checker) -> None:
    """Check the lift on a box."""
    good = True
    for n in range(1, 600):
        for s in range(10):
            count, end = odd_count(n, s)
            for k in range(-4, 5):
                other = n + 2**s * k
                same = all((shortcut_iter(n, i) - shortcut_iter(other, i)) % 2 == 0 for i in range(s))
                good = good and same and odd_count(other, s)[1] == end + 3**count * k
    checker.check('the lift T^s(n + 2^s K) = T^s(n) + 3^(a_s(n)) K on 1 <= n < 600, s <= 9, |K| <= 4', good)


def shortcut_iter(x: int, steps: int) -> int:
    """Return T^steps(x)."""
    for _ in range(steps):
        x = shortcut(x)
    return x


def check_run(checker: Checker) -> None:
    """Check that a number that is -1 modulo 2^r starts with r odd terms."""
    good = True
    for r in range(1, 13):
        w = -1
        while w < 2**15:
            if w > -(2**15):
                good = good and odd_count(w, r)[0] == r
            w += 2**r
        w = -1 - 2**r
        while w > -(2**15):
            good = good and odd_count(w, r)[0] == r
            w -= 2**r
    checker.check('w = -1 modulo 2^r has r odd terms first, for r <= 12 and |w| < 2^15', good)


def check_family(checker: Checker) -> None:
    """Build one small instance of the family of clause (c)."""
    h, s, q = 18, 60, 110
    table = Counter()
    data = {}
    for n in range(2 ** (h - 1) + 1, 2**h, 2):
        count, value = odd_count(n, s)
        table[(value, count)] += 1
        data[n] = (value, count)
    (value, count), size = table.most_common(1)[0]
    r = q - s
    k = (-(1 + value) * pow(3**count, -1, 2**r)) % 2**r
    members = [n for n, key in data.items() if key == (value, count)]
    good = all(odd_count(n + 2**s * k, q)[0] == count + r for n in members)
    inside = all(2**s * k + 1 <= n + 2**s * k <= 2**s * k + 2**h for n in members)
    checker.check(
        f'h = 18, s = 60, q = 110: {size} odd starts share the value {value} and {count} odd terms at the'
        f' time s, and their lifts have {count + r} odd terms among the first q, in one set of 2^18'
        ' consecutive positive integers',
        good and inside and size >= 2 and k >= 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_integers(checker)
    check_floor_and_residues(checker)
    check_size(checker)
    check_lift(checker)
    check_run(checker)
    check_family(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
