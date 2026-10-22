"""Exact finite controls for L883; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
Uses stdlib and tools, writes no files, and should finish in seconds.
Checks mechanical cells 1<=K<=A<=64, three positive realizers per cell,
primitive-root factorizations of words of length at most seven, and
explicit boundary controls. Finite tests do not prove L328, recurrence,
or an unbounded-cell window minimum. No floating-point arithmetic.
"""

from __future__ import annotations

from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Build the word by its one positions."""
    positions = {j * length // weight for j in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def carry(word: tuple[int, ...]) -> int:
    """Return the unnormalized affine carry."""
    value = 0
    for i, bit in enumerate(word):
        value = 3**bit * value + bit * 2**i
    return value


def actual(seed: int, steps: int) -> list[int]:
    """Iterate actual shortcut branches, including the initial value."""
    values = [seed]
    for _ in range(steps):
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return values


def positive_realizer(word: tuple[int, ...]) -> int:
    """Return a positive representative of the word's parity residue."""
    modulus = 1 << len(word)
    seed = -carry(word) * pow(3 ** sum(word), -1, modulus) % modulus
    return seed or modulus


def factors(word: tuple[int, ...], length: int) -> set[tuple[int, ...]]:
    """Return all factors of the specified length in the periodic word."""
    expanded = word * (2 + length // len(word))
    return {expanded[i : i + length] for i in range(len(word))}


def ceiling_rhs(length: int, bound: int) -> int:
    """Evaluate the polynomial side of the contracting length bound."""
    return 6480 * length**14 * (length + bound) + 3 * length


def cutoff(bound: int) -> int:
    """Find the first sufficient cutoff certified in both parities."""
    length = 128
    while 2 ** ((length - 1) // 2) < ceiling_rhs(length, bound) or 2 ** (
        length // 2
    ) < ceiling_rhs(length + 1, bound):
        length += 1
    return length


def check_cells(checks: Checker) -> None:
    """Check all declared mechanical cells and their positive realizers."""
    coding = capacity = bounds = gap = True
    realization = lifts = heights = collisions = True
    cells = seeds = contracting = expanding = 0
    for length in range(1, 65):
        for weight in range(1, length + 1):
            cells += 1
            word = mechanical(length, weight)
            ceiling_word = tuple(
                ((i + 1) * weight + length - 1) // length
                - (i * weight + length - 1) // length
                for i in range(length)
            )
            coding &= word == ceiling_word and sum(word) == weight
            ell = (length - 1) // 2
            for size in {0, 1, length // 3, ell, length - 1, length, length + 1}:
                capacity &= len(factors(word, size)) <= size + 1
            cp = carry(word)
            delta = 2**length - 3**weight
            if delta > 0:
                contracting += 1
                bounds &= 2 * cp <= 3 * length * 2**length
                gap &= delta * 1440 * length**14 > 2**length
            else:
                expanding += 1
                bounds &= 6 * cp >= weight * 2**length
            seed0 = positive_realizer(word)
            for shift in range(3):
                seed = seed0 + shift * 2**length
                values = actual(seed, length)
                seeds += 1
                realization &= tuple(x % 2 for x in values[:-1]) == word
                lift = seed - values[-1]
                lifts &= delta * seed - cp == 2**length * lift
                if delta > 0:
                    heights &= all(
                        2 * value <= 6 * seed + 3 * i for i, value in enumerate(values)
                    )
                    heights &= seed < 2160 * length**14 * (length + abs(lift))
                    if len(set(values)) == len(values):
                        repeated: dict[tuple[int, ...], int] = {}
                        pair = None
                        for i in range(ell + 2):
                            factor = word[i : i + ell]
                            if factor in repeated:
                                pair = (repeated[factor], i)
                                break
                            repeated[factor] = i
                        collisions &= pair is not None
                        if pair is not None:
                            left, right = pair
                            difference = abs(values[left] - values[right])
                            collisions &= difference > 0 and difference % 2**ell == 0
                            collisions &= 2**ell < 3 * (seed + length)
                        collisions &= 2**ell < ceiling_rhs(length, abs(lift))
                else:
                    heights &= 6 * abs(lift) >= weight and length < 12 * abs(lift)
    checks.check(
        'declared 2080 cells and 6240 actual realizers',
        (cells, seeds, contracting, expanding) == (2080, 6240, 1280, 800),
    )
    checks.check('one-position and ceiling codings agree', coding)
    checks.check(
        'finite mechanical factor capacities, including rational boundaries', capacity
    )
    checks.check('normalized carry bounds on both conductor signs', bounds)
    checks.check('finite exact consequences of the imported gap bound', gap)
    checks.check(
        'every positive realizer follows the actual shortcut branches', realization
    )
    checks.check('one-copy lift equals the actual additive return', lifts)
    checks.check('actual orbit height and bounded-return inequalities', heights)
    checks.check(
        'actual equal-factor collisions and the finite length ceiling', collisions
    )


def check_primitive_roots(checks: Checker) -> None:
    """Check exact regrouping factors and the nonzero-lift consequence."""
    good = sign = True
    count = 0
    for length in range(1, 8):
        for word in product((0, 1), repeat=length):
            weight = sum(word)
            if not weight:
                continue
            cp = carry(word)
            delta = 2**length - 3**weight
            for copies in range(2, 6):
                large_word = word * copies
                factor = sum(
                    2 ** (length * (copies - 1 - j)) * 3 ** (weight * j)
                    for j in range(copies)
                )
                large_delta = 2 ** len(large_word) - 3 ** sum(large_word)
                good &= large_delta == factor * delta
                good &= carry(large_word) == factor * cp
                for repetitions in (1, 2, 3):
                    full = large_word * repetitions
                    seed = positive_realizer(full)
                    root_num = delta * seed - cp
                    large_num = large_delta * seed - carry(large_word)
                    modulus = 1 << len(full)
                    good &= root_num % modulus == large_num % modulus == 0
                    root_lift, large_lift = root_num // modulus, large_num // modulus
                    good &= large_lift == factor * root_lift
                    if root_lift:
                        sign &= root_lift * delta > 0
                    if large_lift:
                        good &= abs(large_lift) >= 2 ** (length * (copies - 1))
                        good &= 2 ** len(large_word) <= abs(large_lift) ** 2
                    count += 1
    checks.check(
        '2964 repeated-word primitive-root lift factorizations', good and count == 2964
    )
    checks.check(
        'every nonzero lift after at least two copies has the conductor sign', sign
    )
    one_copy = (1, 0, 1, 0, 1)
    checks.check(
        'the contracting sign rule fails without a second actual copy',
        carry(one_copy) == 37
        and tuple(value % 2 for value in actual(1, 5)[:-1]) == one_copy
        and 2**5 - 3**3 == 5
        and 1 - actual(1, 5)[-1] == -1,
    )
    # w=11 from x=3: the true factor is 2+3=5, not the copy count 2.
    checks.check(
        'copy-count mutation fails the lift multiplier',
        carry((1, 1)) == 5
        and 2**2 - 3**2 == -5
        and (3 - actual(3, 2)[-1]) == -5
        and -5 != 2 * -1,
    )


def check_boundaries(checks: Checker) -> None:
    """Test effective cutoffs and failures of the excluded extensions."""
    expected = {1: 269, 2: 269, 10: 269, 100: 271, 10**6: 297}
    checks.check(
        'effective two-parity cutoff search',
        {bound: cutoff(bound) for bound in expected} == expected
        and 65**15 < 2 * 64**15,
    )
    periodic_capacity = True
    for length in range(2, 41):
        for weight in range(1, length):
            if gcd(length, weight) != 1:
                continue
            word = mechanical(length, weight)
            for size in (length - 1, length, 2 * length):
                periodic_capacity &= len(factors(word, size)) == length
            for repetitions in (2, 3):
                full = word * repetitions
                precision = (repetitions - 1) * length
                prefix_factors = [full[i : i + precision] for i in range(length + 1)]
                periodic_capacity &= len(set(prefix_factors)) == length
                periodic_capacity &= prefix_factors[0] == prefix_factors[-1]
                for extra in (1, 2):
                    size = precision + extra
                    available = [
                        full[i : i + size] for i in range(len(full) - size + 1)
                    ]
                    periodic_capacity &= len(available) == len(set(available))
    checks.check(
        'primitive phase capacity saturates at the repetition precision',
        periodic_capacity,
    )
    checks.check(
        'an unbalanced word defeats the mechanical factor cap',
        len(factors((0, 0, 1, 1), 2)) == 4,
    )

    control_word = (1, 1, 0, 1, 0)
    good = True
    for repetitions in (1, 5, 9, 201):
        seed = (23 + 32**repetitions) // 5
        values = actual(seed, 5 * repetitions)
        good &= 5 * seed == 23 + 32**repetitions
        good &= tuple(x % 2 for x in values[:-1]) == control_word * repetitions
        good &= len(set(values)) == len(values)
        good &= 5 * values[-1] == 23 + 27**repetitions
        good &= values[-1] % 2 == 0
    checks.check('actual primitive multi-copy events with parent lift one', good)
    checks.check(
        'total-length substitution is false on the 201-copy control',
        cutoff(1) <= 5 * 201 and cutoff(1) > 5,
    )
    cycle_word = mechanical(400, 200)
    cycle_values = actual(1, 400)
    checks.check(
        'the trivial cycle fails distinctness at a forbidden one-copy length',
        tuple(x % 2 for x in cycle_values[:-1]) == cycle_word
        and len(set(cycle_values)) == 2
        and ceiling_rhs(400, 1) <= 2**199,
    )


def main() -> int:
    """Run the finite controls and report every failure."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_cells(checks)
    check_primitive_roots(checks)
    check_boundaries(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
