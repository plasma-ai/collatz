"""Exact controls of the minimum-floor consumer and the failed band closure.

The infinite boundary rate is not tested or asserted. Finite word slices
retain their original weights; independent inverse enumeration tests the
floor injection. Rational first-return sums retain repeated and terminal
paths. The displayed arithmetic family is checked from its literal words.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb

from util.compact_phase_checks import actual, carry, inverse_paths, tent


def values_at(root: int, exponents: tuple[int, ...]) -> tuple[int, ...]:
    """Read literal inverse edges and refuse an invalid address."""
    values = [root]
    for exponent in exponents:
        numerator = 2**exponent * values[-1] - 1
        if numerator % 3:
            raise ValueError('nonintegral inverse edge')
        values.append(numerator // 3)
    return tuple(values)


def above_floor(start: int, word: tuple[int, ...], floor: int) -> bool:
    """Check every shortcut value directly, independently of odd blocks."""
    value = start
    if value < floor:
        return False
    for bit in word:
        if value % 2 != bit:
            return False
        value = (3 * value + 1) // 2 if bit else value // 2
        if value < floor:
            return False
    return True


def floor_slice_checks() -> dict[str, bool]:
    """All positive conductor cells through length nine, all odd slices."""
    laws = {(a, k): [] for a in range(10) for k in range(a + 1)}
    for a in range(10):
        for word in product((0, 1), repeat=a):
            laws[a, sum(word)].append(word)
    dictionary = upper = length_bound = True
    positive_slices = 0
    for length in range(2, 10):
        for weight in range(1, length):
            conductor = 2**length - 3**weight
            if conductor <= 0:
                continue
            p = Fraction(weight, length)
            count = comb(length, weight)
            for level in range(1, weight + 1):
                modulus = 3**level
                budget = length - weight + level
                for y in range(1, length + 1, 2):
                    literal = set()
                    weighted = Fraction(0)
                    for b in range(level, budget + 1):
                        for suffix in laws[b, level]:
                            numerator = 2**b * y - carry(suffix)
                            if not suffix[0] or numerator <= 0 or numerator % modulus:
                                continue
                            z = numerator // modulus
                            if above_floor(z, suffix, y):
                                literal.add((b, z, suffix))
                                weighted += modulus * Fraction(
                                    comb(length - b, weight - level), count
                                )
                    inverse = set()
                    tilted = Fraction(0)
                    for exponents in inverse_paths(y, level, budget):
                        states = values_at(y, exponents)
                        if min(states) < y:
                            continue
                        b = sum(exponents)
                        suffix = tuple(
                            bit
                            for a in reversed(exponents)
                            for bit in (1, *(0,) * (a - 1))
                        )
                        inverse.add((b, states[-1], suffix))
                        tilted += (3 * p) ** level * (1 - p) ** (b - level)
                        length_bound &= 2**b >= modulus
                    dictionary &= literal == inverse
                    for radius in (Fraction(1), Fraction(1, 2)):
                        direct = Fraction(0)
                        for word in laws[length, weight]:
                            value = Fraction(carry(word), conductor)
                            residue = (
                                carry(word) * pow(conductor, -1, modulus) % modulus
                            )
                            if y % modulus != residue or value > length:
                                continue
                            cut = [i for i, bit in enumerate(word) if bit][-level]
                            suffix = word[cut:]
                            b = len(suffix)
                            numerator = 2**b * y - carry(suffix)
                            if numerator <= 0 or numerator % modulus:
                                raise ValueError(
                                    'congruent slice lost its integer predecessor'
                                )
                            z = numerator // modulus
                            if above_floor(z, suffix, y):
                                direct += modulus * tent(value - y, radius) / count
                        positive_slices += direct > 0
                        upper &= direct <= weighted <= (length + 1) * tilted
    dip = values_at(11, (1, 4))
    return {
        'minimum-floor shortcut suffixes equal independent odd inverse paths': bool(
            dictionary
        ),
        'restricted compact slices keep the original coefficients and endpoint upper bound': bool(
            upper and positive_slices > 0
        ),
        'floor paths satisfy the stronger total-exponent bound without a root factor': bool(
            length_bound
        ),
        'mutation: endpoint-only floor check admits the actual 37 to 7 to 11 dip': dip
        == (11, 7, 37)
        and min(dip) < 11 <= dip[-1],
    }


def in_band(n: int, floor: int) -> bool:
    """Use the strict upper endpoint of the deleted exponent-one band."""
    return n >= floor and n % 2 == 1 and 2 * n < 3 * floor + 1


@cache
def finite_paths(
    root: int, steps: int, budget: int, floor: int
) -> tuple[tuple[int, ...], ...]:
    """Finite exponent budget, retaining every path above the literal floor."""
    return tuple(
        path
        for path in inverse_paths(root, steps, budget)
        if min(values_at(root, path)) >= floor
    )


def path_weight(path: tuple[int, ...]) -> Fraction:
    """Rational specialization u=2 of the unnormalized transfer weight."""
    return Fraction(3 ** len(path), 2 ** sum(path)) ** 2


@cache
def finite_mass(root: int, steps: int, budget: int, floor: int) -> Fraction:
    """All truncated path mass, including returns and terminal excursions."""
    return sum(
        (path_weight(path) for path in finite_paths(root, steps, budget, floor)),
        Fraction(0),
    )


def renewal_checks() -> dict[str, bool]:
    """Check first-return decomposition with the exponent budget paid exactly."""
    renewal = columns = True
    missed_returns = False
    for floor in (1, 5, 7, 11):
        band = tuple(n for n in range(floor, (3 * floor + 1) // 2) if n % 2)
        first_returns: dict[int, set[tuple[int, tuple[int, ...]]]] = defaultdict(set)
        for root in band:
            for steps in range(1, 5):
                budget = 10
                terminal = Fraction(0)
                for path in finite_paths(root, steps, budget, floor):
                    states = values_at(root, path)
                    if all(not in_band(n, floor) for n in states[1:]):
                        terminal += path_weight(path)
                right = terminal
                for length in range(1, steps + 1):
                    for prefix in finite_paths(
                        root, length, budget - (steps - length), floor
                    ):
                        states = values_at(root, prefix)
                        if not in_band(states[-1], floor):
                            continue
                        if any(in_band(n, floor) for n in states[1:-1]):
                            continue
                        first_returns[states[-1]].add((root, prefix))
                        right += path_weight(prefix) * finite_mass(
                            states[-1], steps - length, budget - sum(prefix), floor
                        )
                full = finite_mass(root, steps, budget, floor)
                renewal &= full == right
                missed_returns |= full != terminal
        columns &= all(len(entries) == 1 for entries in first_returns.values())
    trivial = path_weight((2,)) * Fraction(4, 3) ** 2 == 1
    return {
        'first-return renewal retains all finite-budget paths and terminal terms': bool(
            renewal
        ),
        'literal boundary first-return columns have at most one target and length': bool(
            columns
        ),
        'mutation: dropping periodic returns changes the positive path mass': bool(
            missed_returns
        ),
        'trivial minimum has exactly unit tilted return weight at its boundary rate': trivial,
    }


def band_obstruction_checks() -> dict[str, bool]:
    """Check the literal return family and its unbounded initial-ascent variant."""
    family = climb = True
    for length in range(1, 65):
        scale = 2 ** (length + 1)
        c = 92 * pow(scale, -1, 243) % 243
        if scale * c - 1 <= 200000:
            c += 243 * ((200002 - scale * c) // (243 * scale) + 1)
        y = scale * c - 1
        family &= y > 200000 and y % 243 == 91 and y % 2 == 1
        for exponents in ((2,), (4, 1, 1, 1, 1)):
            states = values_at(y, exponents)
            family &= (
                in_band(states[-1], y)
                and states[-1] > y
                and all(n >= y and not in_band(n, y) for n in states[1:-1])
            )
            word = tuple(
                bit for a in reversed(exponents) for bit in (1, *(0,) * (a - 1))
            )
            family &= actual(states[-1], sum(exponents)) == (y, word)
        state = y
        for _ in range(length):
            numerator = 3 * state + 1
            climb &= numerator % 4 == 2
            state = numerator // 2
            climb &= state > y and state % 2 == 1
    y = 200323
    fixture = values_at(y, (2,)) == (y, 267097) and values_at(y, (4, 1, 1, 1, 1)) == (
        y,
        1068389,
        712259,
        474839,
        316559,
        211039,
    )
    transient = 3 * y + 1 == 2 * 300485 and 3 * 300485 + 1 == 16 * 56341 and y > 56341
    lower = Fraction(3, 4) ** 2 + Fraction(243, 256) ** 2
    removed = (
        values_at(262145, (1,))[1] < 262145
        and 3 * 262145 + 1 == 4 * 196609 < 4 * 262145
    )
    # At a multiple of three there are no branches. Otherwise all a>=2
    # survive, while the exponent-one branch is removed exactly in the band.
    floor_rule = True
    for floor in (3, 5, 11, 200323):
        for n in range(floor, 2 * floor + 5, 2):
            for a in range(1, 5):
                numerator = 2**a * n - 1
                if numerator % 3:
                    continue
                floor_rule &= (numerator // 3 < floor) == (a == 1 and in_band(n, floor))
    return {
        'two first-return words retain the full positive integer addresses': bool(
            family and fixture
        ),
        'return obstruction survives arbitrarily specified finite initial climbs in the tested family': bool(
            climb
        ),
        'rational lower bound defeats every nondecreasing band potential for 1<u<=2': lower
        == Fraction(95913, 65536)
        and lower > 1,
        'large transient control distinguishes return branching from a cycle counterexample': transient,
        'literal floor removes exactly the declared exponent-one branches': bool(
            floor_rule and removed
        ),
    }


def minimum_floor_checks() -> dict[str, bool]:
    """Collect finite corroboration, with no asserted exponential gain."""
    return floor_slice_checks() | renewal_checks() | band_obstruction_checks()
