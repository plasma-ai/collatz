"""Finite author checks for the plus-one mask variant used in the seven-CT attack.

These checks cover bounded-mask closure, the changed restart identity, carry
separation for sums of sparse masks, and contraction of the shadow error.
They do not prove the all-input source theorem or supply a seven-CT compiler.
Run from the repository root with Python, with or without optimization.
"""

from __future__ import annotations

import random


def require(condition: bool, message: object) -> None:
    """Keep all mathematical checks active under optimized Python."""
    if not condition:
        raise RuntimeError(message)


def set_positions(value: int) -> list[int]:
    """Return all nonzero binary positions of a nonnegative integer."""
    require(value >= 0, value)
    return [i for i in range(value.bit_length()) if value >> i & 1]


def check_bounded_map() -> tuple[int, int]:
    """Check actual least-applicable selections and the plus-one reset."""
    selections = 0
    terminal = 0
    for mask in (2, 6, 16, 18, 42, 72, 128, 170):
        for value in range(mask, 2 * mask + 1, 2):
            for denominator in range(2, 17):
                for data in range(1, 26):
                    candidates = [
                        r
                        for r in set_positions(value)
                        if (denominator + r) * data % denominator == 0
                    ]
                    if not candidates:
                        terminal += 1
                        continue
                    r = candidates[0]
                    suffix = value >> r
                    next_mask = mask + suffix + 1
                    next_data = (denominator + r) * data // denominator
                    require(r >= 1 and suffix % 2 == 1, (value, r, suffix))
                    require(
                        mask <= next_mask <= 2 * mask and next_mask % 2 == 0,
                        (mask, value, r, next_mask),
                    )
                    require(next_data > data, (data, next_data))
                    # Acceptance has Y=0 and Z=(suffix+1)/2. The modified
                    # restart adds M+1 to Y and leaves Z unchanged.
                    y, z = mask + 1, (suffix + 1) // 2
                    require(y + 2 * z - 1 == next_mask, (y, z, next_mask))
                    selections += 1
    return selections, terminal


def check_shadow_carries() -> int:
    """Test the bounded-run carry lemma on disjoint spaced mask copies."""
    rng = random.Random(7143)
    cases = 0
    for copies in range(1, 6):
        for _ in range(300):
            occupied: set[int] = set()
            for _ in range(copies):
                previous = -100
                for position in sorted(rng.sample(range(48), 12)):
                    if position - previous < copies + 4 or position in occupied:
                        continue
                    occupied.add(position)
                    previous = position
            shadow = sum(1 << position for position in occupied)
            run = 0
            longest = 0
            for position in range(shadow.bit_length()):
                run = run + 1 if shadow >> position & 1 else 0
                longest = max(longest, run)
            require(longest <= copies, (copies, occupied, longest))
            for error in (1, 2):
                for r in range(copies + 3, 52):
                    require(
                        ((shadow + error) >> r) == (shadow >> r),
                        (copies, occupied, error, r),
                    )
            cases += 1
    return cases


def check_error_and_low_bits() -> tuple[int, int]:
    """Check error contraction and the faithful-run residual bit formula."""
    rng = random.Random(7197)
    errors = 0
    low_masks = 0
    for initial in range(1, 1025):
        error = initial
        for _ in range(16):
            shadow = rng.getrandbits(64)
            shift = rng.randrange(2, 20)
            updated = 1 + ((shadow + error) >> shift) - (shadow >> shift)
            require(1 <= updated <= 1 + (error + 3) // 4, (error, updated))
            error = updated
            errors += 1
        require(error in (1, 2), (initial, error))
    for _ in range(500):
        positions: list[int] = []
        for position in sorted(rng.sample(range(12, 46), 5)):
            if not positions or position - positions[-1] >= 3:
                positions.append(position)
        mask = sum(1 << position for position in positions)
        for r in positions:
            expected = {1, *(position - r for position in positions if position > r)}
            require(set(set_positions((mask >> r) + 1)) == expected, (positions, r))
            low_masks += 1
    return errors, low_masks


def main() -> int:
    """Run all finite checks; exceptions and nonzero exits signal failure."""
    selections, terminal = check_bounded_map()
    shadows = check_shadow_carries()
    errors, low_masks = check_error_and_low_bits()
    print(
        f'[ok] plus-one masks: {selections} accepted selections, '
        f'{terminal} terminal interfaces; {shadows} sparse carry cases; '
        f'{errors} error updates; {low_masks} residual masks'
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
