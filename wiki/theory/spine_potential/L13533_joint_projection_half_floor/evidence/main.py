#!/usr/bin/env python3
"""Checks for L13533: several pieces charged by one projection, and the exponent 0.9654.

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. For a residue
x modulo 2^b, a(x) is the number of odd terms among x, T(x), ..., T^(b-1)(x).
A_(k,b)(z) is the sum over the residues d of (sum over x of z^(a(x) + a(x + d)))^k,
and F_(k,b)(z) = log2 A_(k,b)(z)/(2 k b). The proof page defines the functions
c, omega, S_k, V_k, W_k of a density, the price function psi_l, and the rates
R_L(p_0) and R_L^z.

Checks:

1. The moments. The polynomials A_(k,8) for k = 2, 3, 4, 5, 6, 8, 10, 12, 16,
   24, exactly: their coefficients sum to 2^(8 (k + 1)); their values at 2, 3
   and 1/2 equal the values computed from the definition without
   polynomials; and A_(2,8) is the energy E_8, computed from sums of two
   residues instead of differences. A_(1,b) = (1 + z)^(2b) for b <= 8.
2. Clause (b). A_(k,t+b)(z) <= A_(k,t)(z) A_(k,b)(z) for t + b <= 8, k in
   1, 2, 3, 5 and four rational z. With pseudo-random weights on 3 positions
   followed by a block of 3 positions of one weight, the weighted moment
   modulo 2^6 is at most A_(k,3)(z) times that modulo 2^3, in exact
   rationals. The inequality inside the proof, for pseudo-random nonnegative
   f, f' modulo 8: (sum_v (sum_u f(u) f'(u + v))^k)^2 is at most the product
   of the two moments.
3. Corollary 3.1. For the words of 6 and of 9 letters with each number a of
   ones, and c(x) the number of pairs of them with difference x of offsets:
   c(x) is at most the number of words, and z^(2ak) sum_x c(x)^k is at most
   A_(k,u)(z), for k = 2, 3 and four rational z; and
   A_(k,9) <= A_(k,8) A_(k,1).
4. The projections of Lemma 2.1, on pseudo-random instances with three
   pieces: a set of vectors on which the projections of a family are
   injective, nonnegative functions c_j, and the inequality with the norms
   of exponents 1/f_j, in floating point with a relative margin of 10^-9.
5. Clause (a), the algebra of its proof on pseudo-random data: the identity
   D u = P v + sum K_j R_j w_j, the value R_d w_d of the last form, and the
   product of the values of the forms over the places infinity, 2 and 3,
   which is at most |u| prod |w_j| / P. The clause itself is asymptotic and
   is not tested.
6. The step of Lemma 4.1 on pseudo-random words of 300 letters cut into 30
   sub-blocks: when a prefix count deviates from its mean by more than 10,
   the weighted mean square of the deviations of the sub-block densities
   exceeds (10/(2 * 300))^2.
7. Lemma 5.1 on pseudo-random profiles of 3 pairs and 4 orders, in exact
   rationals: the least cost over the allocations within the budget, found
   by enumerating the vertices, equals the largest value of the dual
   function, found at its breakpoints, and that value is attained at a
   price at most 1/g.
8. The envelope routine against the definition, on pseudo-random lists.
9. The certificate, with the parameters of the proof page: block length 8,
   the ten finite orders with 1 and infinity, the menu of 329 tilts, 2000
   cells of density, prices in steps of 1/4000. Every real input is rounded
   once, in ball arithmetic, to units of 10^-12 in the direction that
   weakens the result; the rest is exact integer and rational arithmetic.
   At L = 5/3 the table of upper bounds of R_L(i/2000) equals the retained
   assets/rates_5_3.txt and does not increase with i; at the threshold 1/2
   it is 0.6002, against the trivial 3/5.
10. The clock, in exact rationals, with sigma = 346/10^4, the reserve
   15/10^6, cells of 10^-4 for v in (1/2, 1] and log2 3 < 1.584962500722:
   the threshold of each cell is the least that satisfies (6.1); (6.2)
   holds; every cell that is not last leads to a lower cell; a descent
   has at most 18 heads and its sum of odd terms is below 11.2394 H; the
   thresholds are 1261/2000 at v = 1/2 and 1173/2000 at v = 1. The table
   equals the retained assets/clock_5_3.txt.
11. The two bounds at the tilt 8/5: L (R_L^z + 15/10^6 - log2(13/10)) - 1 is
   below 0.009440 at L = 133/100 and below 0.069283 at L = 181/100, so below
   9701/10^6 and 69494/10^6. At 181/100 it is below
   L (1 - H_2(8/13)) = 0.0701617....
12. Small sizes, as data. At 15 and 18 bits, on [0, 2^h) and on [-2^h, -1]:
   for every threshold i/2000 the number of starts with at least
   (i/2000) q odd terms among the first q = 5h/3 is at most 2 to the power
   q times the certified rate; and the sums of (8/5)^(a_q) at the two
   horizons are at most 2^(eps h) 2^h (13/10)^q.

What the run cannot show. Clauses (a), (c), (d) and (e) are asymptotic and
their thresholds are not effective. The run checks the finite inequalities
and the certificate that their proofs use, not the bounds themselves; check
12 compares them with small sizes, where they are not claimed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13533_joint_projection_half_floor/evidence/main.py

Runtime: about half a minute.
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from pathlib import Path

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'

UNIT = 10**12
BITS = 8
CELLS = 2000
PRICE_STEPS = 4000
FINITE_ORDERS = (2, 3, 4, 5, 6, 8, 10, 12, 16, 24)
ORDERS = (1, *FINITE_ORDERS, 0)  # 0 stands for the order infinity
RESERVE = Fraction(15, 10**6)
SIGMA = Fraction(346, 10**4)
CLOCK_CELLS = 5000
SLACK = Fraction(1, 10**9)
ALPHA_UP = Fraction(1584962500722, 10**12)
ALPHA_LOW = Fraction(1584962500721, 10**12)
TILT = Fraction(8, 5)
LOSSES = ((Fraction(133, 100), Fraction(9440, 10**6), Fraction(9701, 10**6)),
          (Fraction(181, 100), Fraction(69283, 10**6), Fraction(69494, 10**6)))


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def odd_counts(bits: int) -> list[int]:
    """Return a(x) for every residue x modulo 2^bits."""
    counts = []
    for n in range(1 << bits):
        x, odd = n, 0
        for _ in range(bits):
            odd += x % 2
            x = shortcut(x)
        counts.append(odd)
    return counts


def multiply(first: list[int], second: list[int]) -> list[int]:
    """Return the product of two polynomials given by their coefficients."""
    result = [0] * (len(first) + len(second) - 1)
    for i, x in enumerate(first):
        if x:
            for j, y in enumerate(second):
                result[i + j] += x * y
    return result


def power(base: list[int], exponent: int) -> list[int]:
    """Return a power of a polynomial."""
    result = [1]
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent >>= 1
        if exponent:
            base = multiply(base, base)
    return result


def correlations(bits: int) -> Counter[tuple[int, ...]]:
    """Return the polynomials sum_x z^(a(x) + a(x + d)), with the number of d that give each."""
    counts = odd_counts(bits)
    size = 1 << bits
    rows: Counter[tuple[int, ...]] = Counter()
    for d in range(size):
        row = [0] * (2 * bits + 1)
        for x in range(size):
            row[counts[x] + counts[(x + d) % size]] += 1
        rows[tuple(row)] += 1
    return rows


def moment(rows: Counter[tuple[int, ...]], k: int) -> list[int]:
    """Return the coefficients of A_k from the correlation polynomials."""
    total = [0] * ((len(next(iter(rows))) - 1) * k + 1)
    for row, multiplicity in rows.items():
        for j, coefficient in enumerate(power(list(row), k)):
            total[j] += multiplicity * coefficient
    return total


def value(coefficients: list[int], z: Fraction) -> Fraction:
    """Return the value of a polynomial at a rational point."""
    return sum((c * z**j for j, c in enumerate(coefficients)), Fraction(0))


def moment_of(function: list[Fraction], k: int) -> Fraction:
    """Return sum_d (sum_x f(x) f(x + d))^k for a function on the residues modulo its length."""
    size = len(function)
    return sum((sum(function[x] * function[(x + d) % size] for x in range(size)) ** k for d in range(size)),
               Fraction(0))


def check_moments(checker: Checker) -> tuple[dict[int, dict[int, list[int]]], dict[int, Counter]]:
    """Check the polynomials A_(k,8) and return the moments of every length up to 8."""
    rows = {bits: correlations(bits) for bits in range(1, BITS + 1)}
    moments = {bits: {k: moment(rows[bits], k) for k in (1, 2, 3, 5)} for bits in range(1, BITS)}
    moments[BITS] = {k: moment(rows[BITS], k) for k in (1, *FINITE_ORDERS)}
    checker.check(
        'A_(k,8) has degree 16 k and coefficients of sum 2^(8 (k + 1)), for the ten finite orders',
        all(len(moments[BITS][k]) == 16 * k + 1 and sum(moments[BITS][k]) == 2 ** (8 * (k + 1))
            and min(moments[BITS][k]) >= 0 for k in FINITE_ORDERS),
    )
    counts = odd_counts(BITS)
    size = 1 << BITS
    good = True
    for z in (Fraction(2), Fraction(3), Fraction(1, 2)):
        weights = [z**a for a in counts]
        sums = [sum(weights[x] * weights[(x + d) % size] for x in range(size)) for d in range(size)]
        for k in FINITE_ORDERS:
            good = good and sum(s**k for s in sums) == value(moments[BITS][k], z)
    checker.check('the values of A_(k,8) at 2, 3 and 1/2 equal those computed from the definition', good)
    pairs = [[0] * (2 * BITS + 1) for _ in range(size)]
    for first in range(size):
        for second in range(size):
            pairs[(first + second) % size][counts[first] + counts[second]] += 1
    energy = [0] * (4 * BITS + 1)
    for row in pairs:
        for j, coefficient in enumerate(multiply(row, row)):
            energy[j] += coefficient
    checker.check('A_(2,8) is the energy E_8, computed from sums of two residues', energy == moments[BITS][2])
    binomial = [[math.comb(2 * bits, j) for j in range(2 * bits + 1)] for bits in range(BITS + 1)]
    checker.check(
        'A_(1,b) = (1 + z)^(2b) for b <= 8',
        all(moments[bits][1] == binomial[bits] for bits in range(1, BITS + 1)),
    )
    return moments, rows


def check_lifting(checker: Checker, moments: dict[int, dict[int, list[int]]]) -> None:
    """Check clause (b) at small sizes, with and without weights, and the inequality inside its proof."""
    points = (Fraction(1, 2), Fraction(1), Fraction(8, 5), Fraction(3))
    good = True
    for first in range(1, BITS):
        for second in range(1, BITS + 1 - first):
            for k in (1, 2, 3, 5):
                for z in points:
                    good = good and value(moments[first + second][k], z) <= value(moments[first][k], z) * value(
                        moments[second][k], z)
    checker.check('A_(k,t+b)(z) <= A_(k,t)(z) A_(k,b)(z) for t + b <= 8, k in 1, 2, 3, 5, at four rational z', good)
    rng = random.Random(13533)
    words = {}
    for n in range(64):
        x, letters = n, []
        for _ in range(6):
            letters.append(x % 2)
            x = shortcut(x)
        words[n] = letters
    good = True
    for _ in range(60):
        prefix = [Fraction(rng.randrange(0, 13), 4) for _ in range(3)]
        z = Fraction(rng.randrange(0, 13), 4)
        short = [math.prod((prefix[i] for i in range(3) if words[n][i]), start=Fraction(1)) for n in range(8)]
        long = [math.prod((prefix[i] for i in range(3) if words[n][i]), start=Fraction(1)) * z ** sum(words[n][3:])
                for n in range(64)]
        for k in (2, 3, 4):
            good = good and moment_of(long, k) <= value(moments[3][k] if k in moments[3] else
                                                         moment(correlations(3), k), z) * moment_of(short, k)
    checker.check(
        'with 60 pseudo-random choices of weights on 3 positions and one weight on the next 3, the weighted'
        ' moment modulo 2^6 is at most A_(k,3)(z) times that modulo 2^3, for k = 2, 3, 4',
        good,
    )
    good = True
    for _ in range(300):
        first = [Fraction(rng.randrange(0, 10), 3) for _ in range(8)]
        second = [Fraction(rng.randrange(0, 10), 3) for _ in range(8)]
        for k in (2, 3, 4):
            cross = sum((sum(first[u] * second[(u + v) % 8] for u in range(8)) ** k for v in range(8)), Fraction(0))
            good = good and cross**2 <= moment_of(first, k) * moment_of(second, k)
    checker.check(
        "for 300 pseudo-random pairs of nonnegative functions f, f' modulo 8 and k = 2, 3, 4:"
        " (sum_v (sum_u f(u) f'(u + v))^k)^2 <= A_k[f] A_k[f']",
        good,
    )


def offsets(length: int) -> dict[int, list[int]]:
    """Return the offsets C(w) of the words of a length, grouped by their number of ones."""
    groups: dict[int, list[int]] = {}
    for n in range(1 << length):
        x, offset, ones = n, 0, 0
        for i in range(length):
            if x % 2:
                offset = 3 * offset + (1 << i)
                ones += 1
            x = shortcut(x)
        groups.setdefault(ones, []).append(offset)
    return groups


def check_pairs(checker: Checker, moments: dict[int, dict[int, list[int]]]) -> None:
    """Check Corollary 3.1 on all the words of 6 and of 9 letters."""
    points = (Fraction(1, 2), Fraction(1), Fraction(8, 5), Fraction(3))
    rows9 = correlations(9)
    table = {6: {k: moments[6][k] for k in (2, 3)}, 9: {k: moment(rows9, k) for k in (2, 3)}}
    good = True
    for length in (6, 9):
        for ones, group in offsets(length).items():
            differences = Counter(first - second for first in group for second in group)
            good = good and max(differences.values()) == len(group)
            for k in (2, 3):
                total = sum(count**k for count in differences.values())
                good = good and total <= len(group) ** (k + 1)
                for z in points:
                    good = good and z ** (2 * ones * k) * total <= value(table[length][k], z)
    checker.check(
        'for the words of 6 and of 9 letters with each number a of ones: c(x) <= the number of words,'
        ' sum c^k <= (number of words)^(k + 1), and z^(2ak) sum_x c(x)^k <= A_(k,u)(z), for k = 2, 3',
        good,
    )
    single = {2: [1, 0, 6, 0, 1], 3: [1, 0, 3, 8, 3, 0, 1]}
    good = all(moment(correlations(1), k) == single[k] for k in (2, 3))
    for k in (2, 3):
        for z in points:
            good = good and value(table[9][k], z) <= value(moments[8][k], z) * value(single[k], z)
    checker.check('A_(k,1) = (1 + z^2)^k + (2z)^k and A_(k,9) <= A_(k,8) A_(k,1), for k = 2, 3', good)


def check_projection(checker: Checker) -> None:
    """Check the inequality of Lemma 2.1 on pseudo-random instances with three pieces."""
    rng = random.Random(135332)
    values = range(-2, 3)
    families = (
        (((0, 1), Fraction(1, 3)), ((1, 2), Fraction(1, 3)), ((0, 2), Fraction(1, 3))),
        (((0,), Fraction(1, 2)), ((1,), Fraction(1, 4)), ((2,), Fraction(1, 4))),
        (((0, 1), Fraction(1)),),
        (((0, 1), Fraction(1, 2)), ((2,), Fraction(1, 2))),
    )
    good, sizes = True, []
    for family in families:
        frequency = [sum((weight for subset, weight in family if j in subset), Fraction(0)) for j in range(3)]
        for _ in range(100):
            points = list(product(values, repeat=3))
            rng.shuffle(points)
            chosen: list[tuple[int, ...]] = []
            seen = [set() for _ in family]
            for point in points:
                images = [tuple(point[j] for j in subset) for subset, _ in family]
                if all(image not in seen[index] for index, image in enumerate(images)):
                    chosen.append(point)
                    for index, image in enumerate(images):
                        seen[index].add(image)
            sizes.append(len(chosen))
            functions = [{x: rng.randrange(0, 6) for x in values} for _ in range(3)]
            left = sum(math.prod(functions[j][point[j]] for j in range(3)) for point in chosen)
            right = 1.0
            for j in range(3):
                if frequency[j] == 0:
                    right *= max(functions[j].values())
                else:
                    exponent = float(1 / frequency[j])
                    right *= sum(c**exponent for c in functions[j].values()) ** float(frequency[j])
            good = good and left <= right * (1 + 1e-9)
    checker.check(
        'Lemma 2.1 on 400 pseudo-random instances with three pieces and four families of projections'
        f' (sets of {min(sizes)} to {max(sizes)} vectors)',
        good and min(sizes) >= 2,
    )


def valuation(n: int, p: int) -> int:
    """Return the exponent of p in a nonzero integer."""
    n, e = abs(n), 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def check_places(checker: Checker) -> None:
    """Check the algebra of the proof of clause (a) on pseudo-random data."""
    rng = random.Random(135333)
    good, nonzero = True, 0
    for _ in range(2000):
        d = rng.randrange(1, 4)
        starts = sorted(rng.sample(range(0, 30), d))
        q = starts[-1] + rng.randrange(1, 12)
        ends = sorted(rng.randrange(0, 15) for _ in range(d))
        w = [rng.randrange(-40, 41) for _ in range(d)]
        big_p, big_d = 1 << (q - starts[0]), 3 ** ends[-1]
        r = [1 << (s - starts[0]) for s in starts]
        k = [3 ** (ends[-1] - e) for e in ends]
        inverse = [pow(3**e, -1, 1 << (q - s)) for e, s in zip(ends, starts, strict=True)]
        u = sum(r[j] * inverse[j] * w[j] for j in range(d)) % big_p
        if u > big_p // 2:
            u -= big_p
        rest = big_d * u - sum(k[j] * r[j] * w[j] for j in range(d))
        good = good and rest % big_p == 0
        v = rest // big_p
        vector = [big_d * u, big_p * v] + [k[j] * r[j] * w[j] for j in range(d - 1)]
        last = vector[0] - sum(vector[1:])
        good = good and last == r[-1] * w[-1]
        forms = {'infinity': [vector[0], *vector[2:], last], 2: [*vector[1:], last], 3: vector}
        if all(x != 0 for x in vector) and last != 0:
            nonzero += 1
            size = Fraction(math.prod(abs(x) for x in forms['infinity']))
            size *= Fraction(1, 2 ** sum(valuation(x, 2) for x in forms[2]))
            size *= Fraction(1, 3 ** sum(valuation(x, 3) for x in forms[3]))
            good = good and size <= Fraction(abs(u) * math.prod(abs(x) for x in w), big_p)
    checker.check(
        'on 2000 pseudo-random data with 1 to 3 pieces: D u = P v + sum K_j R_j w_j, the last form is R_d w_d,'
        f' and the product over infinity, 2 and 3 is at most |u| prod |w_j| / P ({nonzero} with no vanishing form)',
        good and nonzero > 500,
    )


def check_levels(checker: Checker) -> None:
    """Check the step of Lemma 4.1 on pseudo-random words."""
    rng = random.Random(135334)
    length, parts, tolerance = 300, 30, 10
    good, irregular = True, 0
    for _ in range(400):
        turn = rng.randrange(60, 240)
        first, second = rng.choice((0.2, 0.5, 0.8)), rng.choice((0.2, 0.5, 0.8))
        word = [int(rng.random() < (first if i < turn else second)) for i in range(length)]
        ones = sum(word)
        density = Fraction(ones, length)
        prefix, worst = 0, Fraction(0)
        for x, letter in enumerate(word, start=1):
            prefix += letter
            worst = max(worst, abs(prefix - density * x))
        if worst > tolerance:
            irregular += 1
            step = length // parts
            spread = sum(
                (Fraction(step, length) * (Fraction(sum(word[i:i + step]), step) - density) ** 2
                 for i in range(0, length, step)), Fraction(0))
            good = good and spread > Fraction(tolerance, 2 * length) ** 2
    checker.check(
        f'the step of Lemma 4.1 on 400 pseudo-random words of 300 letters ({irregular} of them irregular)',
        good and irregular > 50,
    )


def check_duality(checker: Checker) -> None:
    """Check Lemma 5.1 by enumeration on small profiles."""
    rng = random.Random(135335)
    good, interior = True, 0
    for _ in range(300):
        cuts = sorted(rng.sample(range(1, 20), 2))
        mass = [Fraction(cuts[0], 20), Fraction(cuts[1] - cuts[0], 20), Fraction(20 - cuts[1], 20)]
        cost = [[Fraction(rng.randrange(0, 21), 20) for _ in range(4)] for _ in range(3)]
        width = [[Fraction(0)] + [Fraction(rng.randrange(0, 21), 20) for _ in range(3)] for _ in range(3)]
        budget = Fraction(rng.randrange(1, 21), 20)
        primal = None
        for choice in product(range(4), repeat=3):
            used = sum(mass[i] * width[i][choice[i]] for i in range(3))
            spent = sum(mass[i] * cost[i][choice[i]] for i in range(3))
            if used <= budget and (primal is None or spent < primal):
                primal = spent
            for i in range(3):
                for other in range(4):
                    gap = width[i][choice[i]] - width[i][other]
                    if gap == 0:
                        continue
                    base = used - mass[i] * width[i][choice[i]]
                    share = (budget - base - mass[i] * width[i][other]) / (mass[i] * gap)
                    if 0 <= share <= 1:
                        mixed = spent - mass[i] * cost[i][choice[i]] + mass[i] * (
                            share * cost[i][choice[i]] + (1 - share) * cost[i][other])
                        if primal is None or mixed < primal:
                            primal = mixed
        prices = {Fraction(0)}
        for i in range(3):
            for first, second in combinations(range(4), 2):
                if width[i][first] != width[i][second]:
                    price = (cost[i][second] - cost[i][first]) / (width[i][first] - width[i][second])
                    if price >= 0:
                        prices.add(price)
        dual, best_price = None, None
        for price in sorted(prices):
            total = sum(mass[i] * min(cost[i][k] + price * width[i][k] for k in range(4)) for i in range(3))
            total -= price * budget
            if dual is None or total > dual:
                dual, best_price = total, price
        # the first price that attains the maximum is at most 1/g, because the costs are at most 1
        good = good and primal == dual and best_price * budget <= 1
        interior += best_price > 0
    checker.check(
        'Lemma 5.1 on 300 pseudo-random profiles of 3 pairs and 4 orders: the least cost within the budget'
        f' equals the largest value of the dual function, attained at a price at most 1/g ({interior} with a'
        ' positive price)',
        good and interior > 50,
    )


def log2_ball(x: arb) -> arb:
    """Return the base-2 logarithm of a ball."""
    return x.log() / arb(2).log()


def round_up(x: arb) -> int:
    """Return the least integer n for which x < n/UNIT is certified."""
    y = x * UNIT
    n = int(float(y.mid())) - 2
    while not bool(y < n):
        n += 1
    return n


def round_down(x: arb) -> int:
    """Return the largest integer n for which x > n/UNIT is certified."""
    y = x * UNIT
    n = int(float(y.mid())) + 2
    while not bool(y > n):
        n -= 1
    return n


def ceil_div(a: int, b: int) -> int:
    """Return the least integer at least a/b, for b > 0."""
    return -((-a) // b)


def ceil_fraction(x: Fraction) -> int:
    """Return the least integer at least x."""
    return ceil_div(x.numerator, x.denominator)


def menu() -> list[Fraction]:
    """Return the 329 tilts of the certificate."""
    tilts = [Fraction(t, 128) for t in range(64, 385)]
    tilts += [Fraction(1, 8), Fraction(1, 4), Fraction(3, 8)]
    tilts += [Fraction(n) for n in (4, 6, 8, 12, 16)]
    return sorted(set(tilts))


def moment_rates(moments: dict[int, list[int]], tilts: list[Fraction]) -> dict[int, list[int]]:
    """Return upper bounds, in units, of F_(k,8) on the menu, for each finite order."""
    rates = {}
    for k in FINITE_ORDERS:
        coefficients = moments[k]
        degree = len(coefficients) - 1
        row = []
        for z in tilts:
            p, q = z.numerator, z.denominator
            total = sum(c * p**j * q ** (degree - j) for j, c in enumerate(coefficients))
            row.append(round_up((log2_ball(arb(total)) - degree * log2_ball(arb(q))) / (2 * k * BITS)))
        rates[k] = row
    return rates


def entropy_up(i: int) -> int:
    """Return an upper bound, in units, of H_2 on the cell [i/CELLS, (i + 1)/CELLS]."""
    if i in (CELLS // 2 - 1, CELLS // 2):
        return UNIT
    nearest = Fraction(i + 1, CELLS) if i + 1 < CELLS // 2 else Fraction(i, CELLS)
    p = arb(nearest.numerator) / nearest.denominator
    return round_up(-(p * log2_ball(p) + (1 - p) * log2_ball(1 - p)))


def cell_tables(rates: dict[int, list[int]], tilts: list[Fraction]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return upper bounds, in units and by cell and order, of V_k, of W_k, and of V_k + p log2(TILT)."""
    logs_low = [round_down(log2_ball(arb(z.numerator) / z.denominator)) for z in tilts]
    above = [z >= 1 for z in tilts]
    weight_log = round_up(log2_ball(arb(TILT.numerator) / TILT.denominator))
    costs = np.zeros((CELLS, len(ORDERS)), dtype=np.int64)
    widths = np.zeros((CELLS, len(ORDERS)), dtype=np.int64)
    weighted = np.zeros((CELLS, len(ORDERS)), dtype=np.int64)
    for i in range(CELLS):
        entropy = entropy_up(i)
        low, top = Fraction(i, CELLS), Fraction(i + 1, CELLS)
        omega_low = min(Fraction(1), 2 * ALPHA_LOW * low)
        omega_top = min(Fraction(1), 2 * ALPHA_UP * top)
        width = max(Fraction(1), ALPHA_UP * top) * omega_top
        top_weight = ceil_div((i + 1) * weight_log, CELLS)
        for column, k in enumerate(ORDERS):
            if k == 1:
                piece = joint = entropy
            elif k == 0:
                piece = joint = ceil_div(entropy, 2)
            else:
                piece = joint = ceil_div((k + 1) * entropy, 2 * k)
                for index, rate in enumerate(rates[k]):
                    # p log2 z is least at the low end of the cell for z >= 1 and at the top end below 1
                    shift = (i if above[index] else i + 1) * logs_low[index]
                    piece = min(piece, rate - shift // CELLS)
                piece = max(piece, 0)
            joint += top_weight
            if k not in (0, 1) and omega_low == 1:
                for index, rate in enumerate(rates[k]):
                    # an upper bound of log2 TILT - log2 z; p times it is largest at the top end of the
                    # cell when it is positive and at the low end otherwise
                    difference = weight_log - logs_low[index]
                    joint = min(joint, rate + ceil_div((i + 1 if difference >= 0 else i) * difference, CELLS))
            costs[i, column] = ceil_fraction(entropy - omega_low * (entropy - piece))
            factor = Fraction(0) if k == 1 else (Fraction(1) if k == 0 else 1 - Fraction(1, k))
            widths[i, column] = ceil_fraction(width * factor * UNIT)
            weighted[i, column] = joint if omega_low == 1 else costs[i, column] + top_weight
    return costs, widths, weighted


def envelope(values: list[int]) -> list[int]:
    """Return, at the points 0..n, the least concave function above the given values there, rounded up."""
    hull: list[int] = []
    for x, y in enumerate(values):
        while len(hull) >= 2:
            x1, x2 = hull[-2], hull[-1]
            # drop x2 when it lies on or below the chord from x1 to x
            if (values[x2] - values[x1]) * (x - x1) <= (y - values[x1]) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(x)
    result = list(values)
    for left, right in pairwise(hull):
        for x in range(left + 1, right):
            result[x] = ceil_div(values[left] * (right - x) + values[right] * (x - left), right - left)
    return result


def check_envelope(checker: Checker) -> None:
    """Check the envelope routine against the definition by chords."""
    rng = random.Random(135336)
    good = True
    for _ in range(300):
        values = [rng.randrange(0, 1000) for _ in range(rng.randrange(2, 20))]
        expected = []
        for x in range(len(values)):
            best = Fraction(values[x])
            for left in range(x):
                for right in range(x + 1, len(values)):
                    chord = Fraction(values[left] * (right - x) + values[right] * (x - left), right - left)
                    best = max(best, chord)
            expected.append(ceil_fraction(best))
        good = good and envelope(values) == expected
    checker.check('the envelope routine equals the largest chord at every point, on 300 pseudo-random lists', good)


def price_count(horizon: Fraction) -> tuple[Fraction, int]:
    """Return the budget g_L and the number of price cells up to 1/g_L."""
    budget = 2 * (1 - 1 / horizon)
    return budget, ceil_fraction(PRICE_STEPS / budget)


def local_rates(costs: np.ndarray, widths: np.ndarray, horizon: Fraction) -> list[int]:
    """Return upper bounds, in units, of R_L at the thresholds i/CELLS."""
    budget, prices = price_count(horizon)
    best = np.zeros(CELLS + 1, dtype=np.int64)
    scaled = PRICE_STEPS * costs
    for j in range(1, prices + 1):
        # the price cell [(j - 1)/PRICE_STEPS, j/PRICE_STEPS]: widths at its upper end, the charge at its lower end
        cells = (scaled + j * widths).min(axis=1).tolist()
        points = [cells[0]] + [max(a, b) for a, b in pairwise(cells)] + [cells[-1]]
        hull = np.array(envelope(points), dtype=np.int64)
        running = np.maximum.accumulate(hull[::-1])[::-1]
        charge = Fraction(j - 1, PRICE_STEPS) * budget * UNIT
        best = np.maximum(best, -((-running) // PRICE_STEPS) - charge.numerator // charge.denominator)
    return [int(x) for x in best]


def weighted_rate(weighted: np.ndarray, widths: np.ndarray, horizon: Fraction) -> Fraction:
    """Return an upper bound of R_L^z for the tilt of the table of weighted costs."""
    budget, prices = price_count(horizon)
    scaled = PRICE_STEPS * weighted
    best = None
    for j in range(1, prices + 1):
        charge = Fraction(j - 1, PRICE_STEPS) * budget * UNIT * PRICE_STEPS
        top = int((scaled + j * widths).min(axis=1).max()) - charge.numerator // charge.denominator
        best = top if best is None else max(best, top)
    return Fraction(best, PRICE_STEPS * UNIT)


def clock(rates: list[int]) -> tuple[list[int], list[int], list[Fraction], bool]:
    """Return by cell of v the threshold, the most heads and the largest sum of odd terms of a descent from it.

    The last value says whether (6.1) and (6.2) hold and every cell that is not last leads to a lower cell.
    """
    horizon = Fraction(5, 3)
    thresholds, heads, sums = [], [], []
    best_heads: list[int] = []
    best_sums: list[Fraction] = []
    good = True
    i = 0
    for cell in range(CLOCK_CELLS):
        low = Fraction(1, 2) + Fraction(cell, 2 * CLOCK_CELLS)
        top = Fraction(1, 2) + Fraction(cell + 1, 2 * CLOCK_CELLS)

        def saving(index: int, low: Fraction = low) -> Fraction:
            return low * (1 - horizon * (Fraction(rates[index], UNIT) + RESERVE))

        # the rates do not increase with the threshold, so the least threshold that saves moves down as v grows
        while i < CELLS and not saving(i) > SIGMA:
            i += 1
        while i > 0 and saving(i - 1) > SIGMA:
            i -= 1
        good = good and saving(i) > SIGMA and (i == 0 or not saving(i - 1) > SIGMA)
        p = Fraction(i, CELLS)
        factor = 1 - horizon * (1 - ALPHA_UP * p)
        good = good and 0 < factor < 1
        following = top * factor + SLACK
        own = horizon * p * top
        if following <= Fraction(1, 2):
            heads.append(1)
            sums.append(own)
        else:
            target = ceil_fraction((following - Fraction(1, 2)) * 2 * CLOCK_CELLS) - 1  # the cell (low, top] of it
            good = good and 0 <= target < cell
            heads.append(1 + best_heads[target])
            sums.append(own + best_sums[target])
        thresholds.append(i)
        best_heads.append(max(heads[-1], best_heads[-1] if best_heads else 0))
        best_sums.append(max(sums[-1], best_sums[-1] if best_sums else Fraction(0)))
    return thresholds, heads, sums, good


def same_as_asset(name: str, lines: list[str]) -> bool:
    """Write the lines to the output folder and compare them with the retained file of that name."""
    OUTPUT.mkdir(exist_ok=True)
    text = ''.join(line + '\n' for line in lines)
    (OUTPUT / name).write_text(text)
    retained = ASSETS / name
    return retained.exists() and retained.read_text() == text


def check_certificate(checker: Checker, moments: dict[int, list[int]]) -> list[int]:
    """Run the certificate and check the table of rates, the clock and the two bounds at the tilt 8/5."""
    checker.check(
        'log2 3 lies between 1.584962500721 and 1.584962500722',
        bool(log2_ball(arb(3)) > arb(ALPHA_LOW.numerator) / ALPHA_LOW.denominator)
        and bool(log2_ball(arb(3)) < arb(ALPHA_UP.numerator) / ALPHA_UP.denominator),
    )
    tilts = menu()
    costs, widths, weighted = cell_tables(moment_rates(moments, tilts), tilts)
    rates = local_rates(costs, widths, Fraction(5, 3))
    checker.check(
        'at L = 5/3 the table of rates equals the retained assets/rates_5_3.txt and does not increase',
        same_as_asset('rates_5_3.txt', [f'{i} {rate}' for i, rate in enumerate(rates)])
        and all(first >= second for first, second in pairwise(rates)),
    )
    checker.check(
        'at the threshold 1/2 the rate at L = 5/3 is 0.6002, against the trivial 3/5',
        600199 * 10**6 < rates[CELLS // 2] < 600201 * 10**6,
    )
    thresholds, heads, sums, good = clock(rates)
    checker.check(
        'the clock: each threshold is the least that satisfies (6.1), (6.2) holds, and every cell that is not'
        ' last leads to a lower cell',
        good,
    )
    checker.check(
        'the clock: a descent has at most 18 heads and fewer than 11.2394 H odd terms; thresholds 1261/2000 at'
        ' v = 1/2 and 1173/2000 at v = 1',
        max(heads) == 18 and Fraction(112393, 10**4) < max(sums) < Fraction(112394, 10**4)
        and thresholds[0] == 1261 and thresholds[-1] == 1173
        and all(first >= second for first, second in pairwise(thresholds)),
    )
    checker.check(
        'the table of the clock equals the retained assets/clock_5_3.txt',
        same_as_asset('clock_5_3.txt',
                      [f'{cell} {i} {n}' for cell, (i, n) in enumerate(zip(thresholds, heads, strict=True))]),
    )
    z = arb(TILT.numerator) / TILT.denominator
    free_low = Fraction(round_down(log2_ball((1 + z) / 2)), UNIT)
    natural = z / (1 + z)
    entropy_gap = 1 + natural * log2_ball(natural) + (1 - natural) * log2_ball(1 - natural)
    for horizon, bound, stated in LOSSES:
        loss = horizon * (weighted_rate(weighted, widths, horizon) + RESERVE - free_low) - 1
        checker.check(
            f'at the tilt 8/5 and L = {horizon}: L (R_L^z + 15/10^6 - log2(13/10)) - 1 < {float(bound)}'
            f' < {float(stated)}',
            loss < bound < stated,
        )
        if horizon == Fraction(181, 100):
            checker.check(
                'at L = 181/100 that loss is below L (1 - H_2(8/13)) = 0.0701617...',
                bool(arb(loss.numerator) / loss.denominator < arb(181) / 100 * entropy_gap)
                and bool(abs(arb(181) / 100 * entropy_gap - arb('0.0701617')) < arb('1e-7')),
            )
    return rates


def odd_terms(start: int, bits: int, steps: int) -> np.ndarray:
    """Return the number of odd terms among the first `steps` terms of each of 2^bits consecutive starts."""
    x = np.arange(start, start + (1 << bits), dtype=np.int64)
    odd = np.zeros(1 << bits, dtype=np.int64)
    for _ in range(steps):
        parity = x & 1
        odd += parity
        x = np.where(parity == 1, (3 * x + 1) >> 1, x >> 1)
    return odd


def check_small_sizes(checker: Checker, rates: list[int]) -> None:
    """Compare the certified bounds with exact counts at 15 and 18 bits."""
    good_counts, good_sums = True, True
    for bits in (15, 18):
        for start in (0, -(1 << bits)):
            steps = 5 * bits // 3
            histogram = np.bincount(odd_terms(start, bits, steps), minlength=steps + 1)
            tail = np.cumsum(histogram[::-1])[::-1]
            for i, rate in enumerate(rates):
                need = ceil_div(i * steps, CELLS)
                if need <= steps and tail[need] > 0:
                    good_counts = good_counts and math.log2(int(tail[need])) <= steps * rate / UNIT + 1e-9
            for horizon, _, stated in LOSSES:
                steps = int(horizon * bits)
                histogram = np.bincount(odd_terms(start, bits, steps), minlength=steps + 1)
                total = sum((int(count) * TILT**a for a, count in enumerate(histogram)), Fraction(0))
                limit = float(stated) * bits + bits + steps * math.log2(1.3)
                good_sums = good_sums and math.log2(total) <= limit - 1e-9
    checker.check(
        'at 15 and 18 bits, on [0, 2^h) and [-2^h, -1]: at every threshold the number of starts with that many'
        ' odd terms among the first 5h/3 is at most 2^(q R) for the certified R',
        good_counts,
    )
    checker.check(
        'at 15 and 18 bits, on both intervals: the sums of (8/5)^(a_q) at the horizons 133/100 and 181/100 are'
        ' at most 2^(eps h) 2^h (13/10)^q',
        good_sums,
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0], quick=False).parse_args()
    checker = Checker()
    ctx.prec = 300
    moments, _ = check_moments(checker)
    check_lifting(checker, moments)
    check_pairs(checker, moments)
    check_projection(checker)
    check_places(checker)
    check_levels(checker)
    check_duality(checker)
    check_envelope(checker)
    rates = check_certificate(checker, moments[BITS])
    check_small_sizes(checker, rates)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
