#!/usr/bin/env python3
"""Checks for L13516 (the transform at an endpoint, and the hypothesis (T)).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x.
For a seed n, x_s = T^s(n), y_s = x_s + 1 and E_t(n) counts the even terms
among x_0, ..., x_(t-1). q = 2/3, and D_eps(x) is the number of j >= 0 with
x q^j >= 1 and x q^j at distance at least eps from the integers.

Checks (section numbers are those of the proof page):

1. Section 2, on orbits. For seeds 1 to 400 and seven large seeds, and
   3N = 30, 60, 90 steps: the reversed sequence and its error R_j, with
   the sum (2.2) and the bound (2.3); the queue; the identity (2.4) for
   two admissible choices of the letters; and at every free time the
   integrality and the bound on the distance to the integers.
2. Section 2, the probability of a block. For G up to 60 the number of
   weighted paths from 0 to 0 that stay at most 0 is
   C(2G, G) - C(2G, G + 2), and p_G >= (G + 2)^(-3/2).
3. Section 4. For sampled paths: the error u_j, its bound and its sum,
   D_eps(m) <= 2k/eps + 3 and m >= (3/2)^J 2^(-k). For every m up to
   20000: the path of nearest integers, its digits and
   k <= 2 D_eps(m) + 1. For sampled polynomials: the lifted path. For
   sampled paths: the value and valuation of their polynomial. The
   example of Remark 4.2.
4. Section 5. For sampled rational x >= 1 and eps = 1/10, 1/20: the two
   bounds (5.2), with S(x) computed exactly, and |S(x) - S(m)| <= 3/2.
   In double precision, for p = 1/3: the two bounds (5.1).
5. Section 6, on orbits. For seeds 1 to 200 and seven large seeds and
   t = 0, 3, ..., 90: the integers w_j, the recursion of U_j, the sum of
   min(1, U_j), the count of far phases before t, the phase at t, the
   number of later phases above 1, and ln m >= t ln(3/2).
6. Section 7. For every m from 2 to 20000: the nearest integers to
   m (8/27)^i, their steps, the number of non-zero steps against
   2 D_(1/100)(m) + 1, and membership of m in the set of states reached
   with that many paid moves plus one, where that set is built.
7. Controls, section 8: the seed -1; the rational seed 1/7; the cycle
   5, 7, 10 of 3x - 1; the seed 2^t - 1.

What the run cannot show: (F) and (T), which are open, and the floors,
which are conditional on them. The run tests the constructions and the
inequalities of the proofs on data. Check 4 is in double precision in its
last part, and one constant of check 1 is compared in double precision;
everything else is exact, in integers and rationals. The program reads no
input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
RHO = Fraction(8, 27)
NUMERATORS = (9, 27, 81)
WINDOW = 44
LARGE_SEEDS = (
    2**64 - 1,
    2**100 + 1,
    10**30 - 1,
    3**50,
    7 * 2**90 - 1,
    10**24 + 7,
    2**200 - 1,
)
# 6 ln 2 + 1 = 5.1588..., and 3 ln 3 = 3.2958..., 6 ln 2 - 3 ln 3 = 0.8630...
SUM_BOUND = Fraction(5158, 1000)


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound


def step(x: int) -> int:
    """Return T(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def distance(value: Fraction) -> Fraction:
    """Return the distance from a rational to the nearest integer."""
    part = value - value.numerator // value.denominator
    return min(part, 1 - part)


def nearest(value: Fraction) -> int:
    """Return the integer nearest to a rational, the larger one at a tie."""
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def far_count(x: Fraction, epsilon: Fraction) -> int:
    """Return D_eps(x)."""
    count = 0
    phase = Fraction(x)
    while phase >= 1:
        count += distance(phase) >= epsilon
        phase *= Q
    return count


def valuation(value: int | Fraction) -> int:
    """Return the 2-adic valuation of a non-zero rational of odd denominator."""
    numerator = Fraction(value).numerator
    return (numerator & -numerator).bit_length() - 1


def orbit(n: int, length: int) -> list[int]:
    """Return x_0, ..., x_length."""
    values = [n]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def check_endpoint(checker: Checker, quick: bool) -> None:
    """Check 1: the constructions of section 2 on orbits."""
    seeds = [*range(1, 101 if quick else 401), *LARGE_SEEDS]
    labels = (
        'R_0 = 0, R_j >= 0, and the sum of min(1, R_j) is at most 5.158 e <= (6 ln 2 + 1) e',
        'v_T = 2^T y_T / 3^(T-e) <= y_0 + (3^e - 1)/2',
        'the queue: l = e - Q_N, and a free time has Q_i = f_i = 0',
        'the identity (2.4), for the flat choice and for the deepest one',
        'at a free time 3^(d_i) y_(T-3i) is an integer and the distance of z_i from the '
        'integers is at most min(1, R_(3i))',
    )
    flags = [True] * len(labels)
    for n in seeds:
        for triples in (10, 20, 30):
            total = 3 * triples
            xs = orbit(n, total)
            ys = [x + 1 for x in xs]
            even = sum(1 for x in xs[:total] if x % 2 == 0)
            reversed_values = [Fraction(ys[total])]
            errors = [Fraction(0)]
            for j in range(total):
                odd = xs[total - j - 1] % 2 == 1
                reversed_values.append(reversed_values[-1] * (Q if odd else 2))
                errors.append(reversed_values[-1] - ys[total - j - 1])
                flags[0] &= errors[-1] == (
                    errors[-2] * Q if odd else 2 * errors[-2] + 1
                )
            flags[0] &= min(errors) >= 0 and sum(min(1, r) for r in errors[:total]) <= (
                SUM_BOUND * even
            )
            flags[1] &= reversed_values[total] == Fraction(
                2**total * ys[total], 3 ** (total - even)
            ) and reversed_values[total] <= ys[0] + Fraction(3**even - 1, 2)
            counts = [
                sum(1 for j in range(3 * i, 3 * i + 3) if xs[total - j - 1] % 2 == 0)
                for i in range(triples)
            ]
            queue = [0]
            service = []
            for f in counts:
                service.append(min(1, queue[-1] + f))
                queue.append(queue[-1] + f - service[-1])
            flags[2] &= sum(service) == even - queue[-1] and all(
                queue[i] == 0 and counts[i] == 0
                for i in range(triples)
                if not service[i]
            )
            # blocks of free times, and two admissible choices of the letters
            for deep in (False, True):
                letters = [1 if s else 0 for s in service]
                if deep:
                    start = 0
                    while start < triples:
                        if service[start]:
                            start += 1
                            continue
                        end = start
                        while end < triples and not service[end]:
                            end += 1
                        size = end - start
                        for offset in range(size // 2):
                            letters[start + offset] = -1
                            letters[end - 1 - offset] = 1
                        start = end
                drift = 0
                frequency = Fraction(ys[total])
                for i in range(triples):
                    flags[3] &= (
                        frequency
                        == Fraction(3) ** (drift - queue[i]) * reversed_values[3 * i]
                    )
                    if not service[i]:
                        scaled = Fraction(3) ** drift * ys[total - 3 * i]
                        flags[4] &= (
                            drift <= 0
                            and scaled.denominator == 1
                            and distance(frequency) <= min(1, errors[3 * i])
                        )
                    frequency *= RHO * Fraction(3) ** letters[i]
                    drift += letters[i] - service[i]
                flags[3] &= (
                    drift == 0 and frequency == reversed_values[total] / 3 ** queue[-1]
                )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'{len(seeds)} seeds, 30 to 90 steps: {label}', flag)
    c_one = math.log(2) / math.log(9 / 8)
    c_zero = math.log(2) + 81 * math.pi**2 / 17
    b_prime = math.log(8) + math.pi**2 * (6 * math.log(2) + 1) + c_one * math.log(3)
    checker.check(
        "in double precision: C_0 < 47.72, C_1 < 5.89, B' < 59.47 and 6 ln 2 + 1 > 5.158",
        c_zero < 47.72
        and c_one < 5.89
        and b_prime < 59.47
        and 6 * math.log(2) + 1 > 5.158,
    )


def check_blocks(checker: Checker) -> None:
    """Check 2: the probability of a block of free times."""
    formula = True
    bound = True
    weights = {0: 1}
    for size in range(61):
        ways = weights.get(0, 0)
        formula &= ways == comb(2 * size, size) - comb(2 * size, size + 2)
        bound &= ways * ways * (size + 2) ** 3 >= 16**size
        following: dict[int, int] = {}
        for place, weight in weights.items():
            for move, factor in ((-1, 1), (0, 2), (1, 1)):
                if place + move <= 0:
                    following[place + move] = (
                        following.get(place + move, 0) + weight * factor
                    )
        weights = following
    checker.check(
        'for G <= 60 the weighted paths from 0 to 0 that stay at most 0 number '
        'C(2G, G) - C(2G, G + 2)',
        formula,
    )
    checker.check('for G <= 60, p_G >= (G + 2)^(-3/2)', bound)


def sample_path(stream: Stream, length: int) -> tuple[list[int], list[int]]:
    """Return a path from 1 with digits within 2, and its digits."""
    states, digits = [1], []
    for _ in range(length):
        x = states[-1]
        options = [
            a for a in (-2, -1, 0, 1, 2) if (3 * x + a) % 2 == 0 and 3 * x + a >= 2
        ]
        weights = [a for a in options if a == 0] * 4 + options
        a = weights[stream.below(len(weights))]
        states.append((3 * x + a) // 2)
        digits.append(a)
    return states, digits


def check_paths(checker: Checker, quick: bool) -> None:
    """Check 3: the constructions of section 4."""
    stream = Stream(20261130)
    epsilon = Fraction(1, 10)
    first = True
    value = True
    for _ in range(40 if quick else 200):
        states, digits = sample_path(stream, 5 + stream.below(60))
        length = len(digits)
        m = states[-1]
        cost = sum(1 for a in digits if a)
        errors = [states[length - j] - m * Q**j for j in range(length + 1)]
        first &= (
            all(abs(u) < 2 for u in errors)
            and sum(abs(u) for u in errors) <= 2 * cost
            and far_count(Fraction(m), epsilon) <= 20 * cost + 3
            and m * 2 ** (length + cost) >= 3**length
        )
        total = 2 + sum(a * Q ** (i + 1) for i, a in enumerate(digits))
        value &= total == 2 * Q**length * m and valuation(
            total
        ) == 1 + length + valuation(m)
    checker.check(
        'sampled paths: |u_j| < 2, the sum of |u_j| is at most 2k, '
        'D_(1/10)(m) <= 20 k + 3 and m >= (3/2)^J 2^(-k)',
        first,
    )
    checker.check(
        'sampled paths: their polynomial has the value 2 q^J x_J and valuation '
        '1 + J + v_2(x_J)',
        value,
    )
    rounding = True
    top = 4000 if quick else 20000
    for m in range(2, top + 1):
        phases = [Fraction(m)]
        integers = [m]
        while integers[-1] != 1:
            phases.append(phases[-1] * Q)
            integers.append(nearest(phases[-1]))
        length = len(integers) - 1
        digits = [2 * integers[j] - 3 * integers[j + 1] for j in range(length)]
        rounding &= (
            all(abs(a) <= 2 for a in digits)
            and all(
                a == 0
                for j, a in enumerate(digits)
                if distance(phases[j]) < epsilon and distance(phases[j + 1]) < epsilon
            )
            and sum(1 for a in digits if a) <= 2 * far_count(Fraction(m), epsilon) + 1
            and min(integers) >= 1
            and 2 * phases[length] <= 3
            and all(2 * phase >= 3 for phase in phases[:length])
        )
    checker.check(
        f'for every m from 2 to {top}: the nearest integers to m q^j form a path with '
        f'digits within 2, zero between two near phases, and k <= 2 D_(1/10)(m) + 1',
        rounding,
    )
    lifted = True
    for _ in range(40 if quick else 200):
        terms = {}
        exponent = 0
        for _ in range(1 + stream.below(12)):
            exponent += 1 + stream.below(4)
            terms[exponent] = (-2, -1, 1, 2)[stream.below(4)]
        total = 2 + sum(a * Q**e for e, a in terms.items())
        depth = valuation(total)
        prefix = Fraction(2)
        states = [1]
        for i in range(1, depth):
            prefix += terms.get(i, 0) * Q**i
            point = prefix / (2 * Q**i)
            lifted &= point.denominator == 1 and point >= 1
            lifted &= 2 * point == 3 * states[-1] + terms.get(i, 0)
            states.append(int(point))
        lifted &= total != 0
    checker.check(
        'sampled polynomials 2 + sum a_i q^(e_i): the prefixes through v - 1 lift to a '
        'path of positive integers',
        lifted,
    )
    example = True
    for size in range(4, 41):
        m = 3**size + 1
        canonical = []
        x = m
        for _ in range(size):
            below = nearest(Fraction(2 * x, 3))
            canonical.append(2 * x - 3 * below)
            x = below
        phases = [Fraction(m) * Q**j for j in range(size + 1)]
        rounded = [nearest(phase) for phase in phases]
        direct = [2 * rounded[j] - 3 * rounded[j + 1] for j in range(size)]
        example &= all(a == -1 for a in canonical) and direct[:2] == [-1, 2]
        example &= all(a == 0 for a in direct[2 : size - 1])
    checker.check(
        'for m = 3^L + 1, 4 <= L <= 40: the first L canonical digits are -1, and the '
        'digits of the nearest integers begin -1, 2, 0, ..., 0',
        example,
    )


def squares(x: Fraction) -> Fraction:
    """Return S(x), the sum of the squared distances of x q^j from the integers."""
    total = Fraction(0)
    phase = Fraction(x)
    while 2 * phase >= 1:
        total += distance(phase) ** 2
        phase *= Q
    return total + phase**2 / (1 - Q**2)


def check_fourier(checker: Checker, quick: bool) -> None:
    """Check 4: the bounds of section 5."""
    stream = Stream(5)
    sandwich = True
    rounding = True
    points = [Fraction(m) for m in range(1, 200)]
    for _ in range(60 if quick else 400):
        points.append(Fraction(1 + stream.below(10**6), 1 + stream.below(1000)))
    points = [x for x in points if x >= 1]
    for x in points:
        total = squares(x)
        for epsilon in (Fraction(1, 10), Fraction(1, 20)):
            count = far_count(x, epsilon)
            sandwich &= (
                epsilon**2 * count
                <= total
                <= Fraction(count, 4) + (epsilon**2 * (count + 1) + 1) / (1 - Q**2)
            )
        rounding &= abs(total - squares(Fraction(nearest(x)))) <= Fraction(3, 2)
    checker.check(
        f'{len(points)} rational points, eps = 1/10 and 1/20: the two bounds (5.2)',
        sandwich,
    )
    checker.check(
        'the same points: |S(x) - S(m)| <= 3/2 at the nearest integer m', rounding
    )
    weight = 4 * (1 / 3) * (2 / 3)
    both = True
    for x in points[:150]:
        cost = 0.0
        phase = float(x)
        for _ in range(400):
            cost -= 0.5 * math.log(1 - weight * math.sin(math.pi * phase) ** 2)
            phase *= 2 / 3
        total = float(squares(x))
        both &= (
            2 * weight * total - 1e-9
            <= cost
            <= math.pi**2 * weight * total / (2 * (1 - weight)) + 1e-9
        )
    checker.check(
        'in double precision, p = 1/3: the two bounds (5.1) at 150 points', both
    )


def check_floor(checker: Checker, quick: bool) -> None:
    """Check 5: the construction of section 6 on orbits."""
    seeds = [*range(1, 51 if quick else 201), *LARGE_SEEDS]
    epsilon = Fraction(1, 10)
    labels = (
        'the w_j are integers, U_0 = 0, and U_(j+1) = q U_j or q U_j + 3^(e-i)',
        'the sum of min(1, U_j) over j < t is at most 3.3 e^2 + 0.87 e',
        'at most 10 (3.3 e^2 + 0.87 e) indices j < t have m q^j at distance >= 1/10',
        'm q^t = y_0 + U_t <= y_0 + (3^e - 1)/2',
        'at most 1 + log_(3/2)(n + 1 + 3^e) indices j >= t have m q^j >= 1',
        'm >= (3/2)^t',
    )
    flags = [True] * len(labels)
    for n in seeds:
        xs = orbit(n, 90)
        for t in range(0, 91, 3):
            even = sum(1 for x in xs[:t] if x % 2 == 0)
            m = 3**even * (xs[t] + 1)
            bound = Fraction(33, 10) * even**2 + Fraction(87, 100) * even
            gap = Fraction(0)
            seen = 0
            total = Fraction(0)
            far = 0
            for j in range(t):
                total += min(1, gap)
                far += distance(m * Q**j) >= epsilon
                if xs[t - j - 1] % 2 == 0:
                    seen += 1
                    gap = Q * gap + 3 ** (even - seen)
                else:
                    gap = Q * gap
                shadow = m * Q ** (j + 1) - gap
                flags[0] &= shadow == 3 ** (even - seen) * (xs[t - j - 1] + 1)
            flags[0] &= seen == even
            flags[1] &= total <= bound
            flags[2] &= far <= 10 * bound
            flags[3] &= m * Q**t == n + 1 + gap and gap <= Fraction(3**even - 1, 2)
            later = 0
            phase = m * Q**t
            while phase >= 1:
                later += 1
                phase *= Q
            flags[4] &= later == 0 or Fraction(3, 2) ** (later - 1) <= n + 1 + 3**even
            flags[5] &= m * 2**t >= 3**t
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'{len(seeds)} seeds, t up to 90, m = 3^e y_t: {label}', flag)


def successors(x: int) -> set[int]:
    """Return the paid successors of a state of the game of L13506."""
    found = set()
    for m in NUMERATORS:
        lowest = max(1, -((WINDOW - m * x) // 8))
        found.update(range(lowest, (m * x + WINDOW) // 8 + 1))
    return found


def reachable(levels: int) -> list[set[int]]:
    """Return R_0, ..., R_levels of the game of L13506."""
    sets = [{1}]
    for _ in range(levels):
        current = set(sets[-1])
        stack = [y for x in sets[-1] for y in successors(x)]
        while stack:
            x = stack.pop()
            if x in current:
                continue
            current.add(x)
            if x % 8 == 0:
                stack.append(27 * x // 8)
        sets.append(current)
    return sets


def check_power(checker: Checker, quick: bool) -> None:
    """Check 6: the construction of section 7."""
    sets = reachable(3 if quick else 4)
    epsilon = Fraction(1, 100)
    steps = True
    member = True
    looked_up = 0
    top = 4000 if quick else 20000
    for m in range(2, top + 1):
        phases = [Fraction(m)]
        while phases[-1] >= 2:
            phases.append(phases[-1] * RHO)
        integers = [nearest(phase) for phase in phases]
        length = len(phases) - 1
        defects = [8 * integers[i] - 27 * integers[i + 1] for i in range(length)]
        paid = sum(1 for d in defects if d)
        steps &= (
            integers[-1] in (1, 2)
            and 27 * phases[-1] >= 16
            and all(abs(d) <= 17 for d in defects)
            and all(
                d == 0
                for i, d in enumerate(defects)
                if distance(phases[i]) < epsilon and distance(phases[i + 1]) < epsilon
            )
            and paid <= 2 * far_count(Fraction(m), epsilon) + 1
        )
        if paid + 1 < len(sets):
            looked_up += 1
            member &= m in sets[paid + 1]
    checker.check(
        f'for every m from 2 to {top}: the nearest integers to m (8/27)^i end at 1 or 2, '
        f'their steps are within 17 and zero between two near phases, and the non-zero '
        f'steps number at most 2 D_(1/100)(m) + 1',
        steps,
    )
    checker.check(
        f'each of the {looked_up} such m with at most {len(sets) - 2} non-zero steps lies '
        f'in the set of states reached with one more paid move',
        member and looked_up > 0,
    )


def check_controls(checker: Checker) -> None:
    """Check 7: the controls of section 8."""
    checker.check(
        'at the seed -1 the step is odd and returns -1, so y_t = 0',
        (3 * -1 + 1) // 2 == -1 and -1 % 2 == 1,
    )
    start = Fraction(1, 7)
    values = [start]
    odd = True
    for _ in range(3):
        odd &= values[-1].numerator % 2 == 1
        values.append((3 * values[-1] + 1) / 2)
    checker.check(
        'the seed 1/7 makes three odd steps, y_3 = 27/7, at distance 1/7 > 1/10 from the '
        'integers',
        odd
        and values[3] + 1 == Fraction(27, 7)
        and distance(Fraction(27, 7)) == Fraction(1, 7),
    )
    cycle = [5, 7, 10, 5]
    moves = all(
        cycle[i + 1]
        == (cycle[i] // 2 if cycle[i] % 2 == 0 else (3 * cycle[i] - 1) // 2)
        for i in range(3)
    )
    checker.check(
        'for 3x - 1 the cycle 5, 7, 10 has one even step in three, and y = x - 1 '
        'returns to 4, below (3/2)^3 * 4 / 3',
        moves and Fraction(27, 8) * 4 / 3 > 4,
    )
    silent = True
    for t in range(1, 201):
        x = 2**t - 1
        for _ in range(t):
            silent &= x % 2 == 1
            x = step(x)
    checker.check('for n = 2^t - 1 and t <= 200 the first t steps are odd', silent)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_endpoint(checker, args.quick)
    check_blocks(checker)
    check_paths(checker, args.quick)
    check_fourier(checker, args.quick)
    check_floor(checker, args.quick)
    check_power(checker, args.quick)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
