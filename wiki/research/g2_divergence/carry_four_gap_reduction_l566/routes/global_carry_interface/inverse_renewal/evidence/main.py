"""Exact controls for killed inverse renewal; full scope also in --quick.

Run from the repository root using uv run --no-sync python. Stdlib exact
integers/Fractions and tools.Checker; no files written. Expected runtime a
few seconds. The finite orbits are convergent controls, not DEEP examples.
Universal support and terminal statements have separate mathematical proofs.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def require(condition: bool, label: str) -> None:
    """Fail a construction precondition even when Python is optimized."""
    if not condition:
        raise ValueError(label)


def odd_step(value: int) -> tuple[int, int]:
    """Return the actual next odd value and its exact halving exponent."""
    require(value > 0 and value % 2 == 1, "positive odd input required")
    successor = 3 * value + 1
    exponent = (successor & -successor).bit_length() - 1
    return successor >> exponent, exponent


def shortcut(value: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Simulate literal shortcut steps and retain the observed word."""
    bits = []
    for _ in range(length):
        bit = value % 2
        bits.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
    return value, tuple(bits)


def inverse_path(value: int, exponents: tuple[int, ...]) -> list[int]:
    """Construct a path only after checking every integer guard."""
    values = [value]
    for exponent in exponents:
        numerator = 2**exponent * values[-1] - 1
        require(exponent >= 1 and numerator > 0 and numerator % 3 == 0,
                "illegal positive inverse")
        predecessor = numerator // 3
        require(odd_step(predecessor) == (values[-1], exponent),
                "inverse is not the literal odd branch")
        values.append(predecessor)
    return values


def first_absorption_masses(floor: int) -> dict[int, Fraction]:
    """Compute the whole shadow in these terminating finite controls."""
    masses: dict[int, Fraction] = {}
    for start in range(1, floor, 2):
        value, clock = odd_step(start)
        seen: set[int] = set()
        while value >= floor:
            require(value not in seen and len(seen) < 10000,
                    "finite control did not return below its floor")
            seen.add(value)
            masses[value] = masses.get(value, Fraction(0)) + Fraction(1, 2**clock)
            value, exponent = odd_step(value)
            clock += exponent
    return masses


def progression_pair(modulus: int, residue: int, parameter: int) -> tuple[int, ...]:
    """Build the two positive starts and their distinct odd predecessors."""
    require(modulus % 2 == 0 and 0 < residue < modulus and residue % 2 == 1,
            "positive odd progression required")
    prefix_length = (modulus & -modulus).bit_length() - 1
    constant, word = shortcut(residue, prefix_length)
    difference = 3**sum(word) * (modulus >> prefix_length)
    order = 1
    power = 4 % (3 * difference)
    while power != 1:
        order += 1
        require(order <= 3 * difference, "finite unit order not found")
        power = 4 * power % (3 * difference)
    first = next(t for t in range(4) if (constant + difference * t) % 4 == 3)
    index = first + 4 * parameter
    left = constant + difference * index
    right = 4**order * left + (4**order - 1) // 3
    require((right - constant) % difference == 0, "lost image progression")
    start_left = residue + modulus * index
    start_right = residue + modulus * ((right - constant) // difference)
    require(shortcut(start_left, prefix_length) == (left, word), "left literal prefix")
    require(shortcut(start_right, prefix_length) == (right, word), "right literal prefix")
    return start_left, start_right, left, right, order


def main() -> int:
    """Recompute the exact controls without a cached success input."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()

    masses = first_absorption_masses(111)
    rhs = {y: Fraction(1, 2) for y in range(111, 167, 2) if y % 3 == 2}
    for value, mass in masses.items():
        successor, exponent = odd_step(value)
        if successor >= 111:
            rhs[successor] = rhs.get(successor, Fraction(0)) + mass / 2**exponent
    checks.check("complete finite shadow satisfies the full Bellman equation", masses == rhs)
    checks.check("floor 111 named support controls", len(masses) == 40 and max(masses) == 3077)
    checks.check("actual endpoint has exactly the retained absorption weight",
                 masses.get(319) == Fraction(1, 2**19))
    checks.check("all five half-neighbor masses are zero",
                 all(value not in masses for value in (159, 239, 359, 539, 809)))
    path = (2, 1, 2, 1, 1, 3, 2, 1, 1, 1, 2, 1, 1)
    values = inverse_path(319, path)
    checks.check("literal first absorption from 319 ends at 103",
                 values[-1] == 103 and min(values[:-1]) >= 111 and sum(path) == 19)

    band_ok = True
    for floor in range(3, 40, 2):
        for value in range(floor, 4 * floor + 1, 2):
            observed = [a for a in range(1, 9)
                        if (2**a * value - 1) % 3 == 0
                        and 0 < (2**a * value - 1) // 3 < floor]
            expected = [1] if value % 3 == 2 and 2 * value < 3 * floor + 1 else []
            band_ok &= observed == expected
    checks.check("finite absorption-band dictionary", band_ok)
    checks.check("floors 3 and 7 have zero absorption everywhere",
                 first_absorption_masses(3) == first_absorption_masses(7) == {})

    q = Fraction(15, 16)
    minimum = (q**5 + q**7) / (1 - q**6)
    gamma = Fraction(11, 36) * minimum
    tails_ok = True
    for residue in (1, 2, 4, 5, 7, 8):
        legal = [a for a in range(2, 8)
                 if (2**a * residue - 1) % 3 == 0
                 and (2**a * residue - 1) % 9 != 0]
        tails_ok &= len(legal) == 2
        tail = sum((q**a for a in legal), Fraction(0)) / (1 - q**6)
        tails_ok &= tail >= minimum
        for a in range(2, 26):
            actual = ((2**a * residue - 1) % 3 == 0
                      and (2**a * residue - 1) % 9 != 0)
            tails_ok &= actual == any((a - entry) % 6 == 0 for entry in legal)
    checks.check("six exact residue tails support the universal power bound", tails_ok)
    checks.check("terminal growth factor is strictly above one",
                 gamma == Fraction(446428125, 344741824) and gamma > 1)
    clipped_row = (Fraction(1, 2**4) + Fraction(1, 2**6)) / (1 - Fraction(1, 2**6))
    checks.check("unit clipping at floor 7 fails at its value 7",
                 clipped_row == Fraction(5, 63) < 1)

    pairs_ok = True
    pair_count = 0
    for modulus in range(2, 25, 2):
        for residue in range(1, modulus, 2):
            targets = []
            for parameter in range(3):
                x, xx, y, yy, order = progression_pair(modulus, residue, parameter)
                target, exponent = odd_step(y)
                other_target, other_exponent = odd_step(yy)
                pairs_ok &= 0 < x < xx and x % modulus == xx % modulus == residue
                pairs_ok &= y != yy and exponent == 1 and other_exponent == 1 + 2 * order
                pairs_ok &= target == other_target
                targets.append(target)
                pair_count += 1
            pairs_ok &= targets[0] < targets[1] < targets[2]
    checks.check("234 literal collision pairs cover the stated progression grid",
                 pairs_ok and pair_count == 234)

    spine = {111: Fraction(1)}
    value, clock = 111, 0
    for _ in range(10000):
        value, exponent = odd_step(value)
        clock += exponent
        if value < 111:
            break
        require(value not in spine, "control source repeated before exit")
        spine[value] = Fraction(1, 2**clock)
    else:
        raise ValueError("control source did not exit")
    transported: dict[int, Fraction] = {}
    for value, mass in spine.items():
        successor, exponent = odd_step(value)
        if successor >= 111:
            transported[successor] = transported.get(successor, Fraction(0)) + mass / 2**exponent
    residual = {value: mass - transported.get(value, Fraction(0))
                for value, mass in spine.items()}
    checks.check("literal stopped source has one uncancelled injection",
                 set(transported) <= set(spine)
                 and {value: mass for value, mass in residual.items() if mass} == {111: 1})

    first = inverse_path(200323, (2,))
    second = inverse_path(200323, (4, 1, 1, 1, 1))
    checks.check("same literal return paths retain both endpoints",
                 first == [200323, 267097]
                 and second == [200323, 1068389, 712259, 474839, 316559, 211039])
    checks.check("discounted and tilted path laws have opposite return tests",
                 Fraction(1, 4) + Fraction(1, 256) == Fraction(65, 256) < 1
                 and Fraction(3, 4)**2 + Fraction(243, 256)**2 == Fraction(95913, 65536) > 1)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
