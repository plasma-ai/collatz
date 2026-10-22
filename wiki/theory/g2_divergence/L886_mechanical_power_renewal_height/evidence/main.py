"""Exact finite controls for L886; default and --quick have the same scope.

Run from the repository root with uv run --no-sync python and this path.
Uses stdlib and tools, writes no files, and should finish in seconds.
Checks all binary words of lengths 1..9 at candidate square lifts -8..8;
all mechanical rotations with 1<=N<=B<=32; and every contained square
in the explicitly constructed 3424-step positive orbit segment below.
No divergent-orbit inventory, infinite recurrence or source theorem is
verified by these finite computations. All arithmetic is exact.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Build the canonical word by its one positions."""
    positions = {j * length // weight for j in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def carry(word: tuple[int, ...]) -> int:
    """Compose the affine carry in the actual word order."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def orbit(seed: int, steps: int) -> list[int]:
    """Follow actual shortcut branches and retain both endpoints."""
    values = [seed]
    for _ in range(steps):
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return values


def certificate(length: int, halo: int, bound: int) -> bool:
    """Test exactly the sufficient integer inequality in part (b)."""
    exponent = length // 2 - 9 - 2 * halo
    return (
        length >= 36
        and halo >= 0
        and bound >= 1
        and exponent >= 0
        and (1 << exponent) >= 2160 * (bound + 1) * (3 * (length + halo)) ** 15
    )


def check_square_heights(checks: Checker) -> None:
    """Check guards, signs and heights on the declared small word grid."""
    words = realized = 0
    gap = guards = lifts = heights = True
    for length in range(1, 10):
        for word in product((0, 1), repeat=length):
            words += 1
            weight, cp = sum(word), carry(word)
            delta = (1 << length) - 3**weight
            if weight:
                gap &= 1440 * length**14 * abs(delta) > max(1 << length, 3**weight)
            for lift in range(-8, 9):
                numerator = cp + (1 << (2 * length)) * lift
                if numerator % delta:
                    continue
                seed = numerator // delta
                if seed <= 0:
                    continue
                values = orbit(seed, 2 * length)
                guards &= tuple(value % 2 for value in values[:-1]) == word * 2
                lifts &= seed - values[length] == (1 << length) * lift
                heights &= seed < (1440 * (abs(lift) + 1) * length**14 * (1 << length))
                realized += 1
    checks.check(
        'declared 1022 words and 191 actual squares', (words, realized) == (1022, 191)
    )
    checks.check('two-sided finite conductor separation', gap)
    checks.check('literal square branch guards and signed lifts', guards and lifts)
    checks.check(
        'square height bounds including zero-weight and zero-lift cases', heights
    )


def check_mechanical_returns(checks: Checker) -> None:
    """Check carry and actual-return estimates on all specified rotations."""
    rotations = 0
    coding = carries = guards = heights = True
    for length in range(1, 33):
        for weight in range(1, length + 1):
            word = mechanical(length, weight)
            ceiling_word = tuple(
                ((i + 1) * weight + length - 1) // length
                - (i * weight + length - 1) // length
                for i in range(length)
            )
            coding &= word == ceiling_word
            for shift in range(length):
                rotated = word[shift:] + word[:shift]
                cp = carry(rotated)
                carries &= 2 * cp <= 3 * length * max(1 << length, 3**weight)
                delta = (1 << length) - 3**weight
                modulus = 1 << length
                seed = cp * pow(delta, -1, modulus) % modulus or modulus
                values = orbit(seed, length)
                lift = seed - values[-1]
                guards &= tuple(value % 2 for value in values[:-1]) == rotated
                guards &= delta * seed - cp == modulus * lift
                heights &= seed < 2160 * (abs(lift) + 1) * length**15
                rotations += 1
    checks.check(
        'declared 11440 mechanical rotations and coding convention',
        rotations == 11440 and coding,
    )
    checks.check('rotated mechanical carry bound on both signs', carries)
    checks.check(
        'literal rotated returns and polynomial start-height bound', guards and heights
    )


def check_contained_squares(checks: Checker) -> None:
    """Enumerate every square in one explicitly realized large interval."""
    length, weight, repetitions, halo, bound = 1054, 665, 3, 131, 1
    word = mechanical(length, weight)
    cp = carry(word)
    delta = (1 << length) - 3**weight
    modulus = 1 << (repetitions * length)
    seed = cp * pow(delta, -1, modulus) % modulus + modulus
    old_lift, remainder = divmod(delta * seed - cp, modulus)
    values = orbit((1 << halo) * seed, repetitions * length + 2 * halo)
    bits = tuple(value % 2 for value in values[:-1])
    actual = (
        len(bits) == 3424
        and values[halo] == seed
        and bits[halo : halo + repetitions * length] == word * repetitions
        and remainder == 0
        and old_lift != 0
    )
    band = (1 << (length - 2)) <= 3**weight <= (1 << (length + 2))
    checks.check(
        'large finite event is positive, actual and in the stated band', actual and band
    )
    checks.check(
        'sufficient halo certificate at the declared replacement bound',
        certificate(length, halo, bound),
    )
    lower_exponent = (repetitions - 1) * length - 2 * repetitions - halo - 3
    checks.check(
        'literal values throughout both halos obey the lower bound',
        all(value > 1 << lower_exponent for value in values),
    )

    count = 0
    minimum: int | None = None
    minimum_pair: tuple[int, int] | None = None
    integral = excluded = True
    total = len(bits)
    for period in range(1, total // 2 + 1):
        common = 0
        for start in range(total - period - 1, -1, -1):
            common = common + 1 if bits[start] == bits[start + period] else 0
            if common < period:
                continue
            difference = values[start] - values[start + period]
            lift, remainder = divmod(difference, 1 << period)
            integral &= remainder == 0
            excluded &= abs(lift) > bound
            count += 1
            if minimum is None or abs(lift) < minimum:
                minimum, minimum_pair = abs(lift), (start, period)
    checks.check(
        'complete contained-square census has the pinned count and minimizer',
        count == 26627 and minimum_pair == (131, 1054),
    )
    checks.check(
        'all 26627 actual square lifts are integral and above the bound',
        integral and excluded,
    )
    checks.check(
        'smallest square lift has the specified exact bit length',
        minimum is not None and minimum.bit_length() == 2094,
    )


def check_boundaries(checks: Checker) -> None:
    """Preserve controls for essential hypotheses and integer rounding."""
    # The actual trivial cycle uses 10. Repetition lift is zero, so the
    # repeated-word identity alone has no large-start consequence. This
    # small control does not meet part (b)'s large near-critical band.
    checks.check(
        'zero-lift repeated 10 has no large-start consequence',
        carry((1, 0)) == 1
        and (4 - 3) * 1 - 1 == 0
        and tuple(x % 2 for x in orbit(1, 12)[:-1]) == (1, 0) * 6,
    )
    checks.check(
        'halo certificate refuses an excessive halo or lift bound',
        not certificate(1054, 600, 1) and not certificate(1054, 131, 1 << 1000),
    )


def main() -> int:
    """Run the full finite evidence, with exit-determining checks."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_square_heights(checks)
    check_mechanical_returns(checks)
    check_contained_squares(checks)
    check_boundaries(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
