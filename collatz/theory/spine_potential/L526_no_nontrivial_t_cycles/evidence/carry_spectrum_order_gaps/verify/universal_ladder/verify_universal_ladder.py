#!/usr/bin/env python3
"""Independent exact reproduction for batch subject 1.

This deliberately does not import or call the author's audit.  Cell spectra are
built from bit masks and Horner evaluation of the defining carry, while the
universal side is built by recursively enumerating bounded integer partitions.
All comparisons use ``int`` or ``Fraction``.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


CONTROLS = ("closed-cap", "wrong-anchor", "wrong-rung")


class CheckFailure(Exception):
    """A check found an exact witness against the values under test."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def pow2(exponent: int) -> Fraction:
    """Exact 2**exponent, including negative exponents."""
    if exponent >= 0:
        return Fraction(1 << exponent, 1)
    return Fraction(1, 1 << (-exponent))


def phi(sequence: tuple[int, ...]) -> Fraction:
    """Evaluate Phi by a rational recurrence, not by the author's formula code."""
    weight = Fraction(1)
    total = Fraction(0)
    for value in sequence:
        total += 4 * weight * ((1 << value) - 1)
        weight *= Fraction(3, 2)
    return total


def direct_cell(A: int, K: int, wrong_anchor: bool) -> set[Fraction]:
    """Build C(A,K) directly from masks; evaluate each carry by Horner's rule."""
    values: set[Fraction] = set()
    anchor = 3**K if wrong_anchor else 3**K - 2**K
    scale = pow2(K - 3)
    word_count = 0
    for mask in range(1 << A):
        if mask.bit_count() != K:
            continue
        carry = 0
        for q in range(A):
            if mask & (1 << q):
                carry = 3 * carry + (1 << q)
        values.add(Fraction(carry - anchor, 1) / scale)
        word_count += 1
    require(
        len(values) == word_count,
        f"cell-injectivity witness A={A} K={K}: {word_count} words, "
        f"{len(values)} values",
    )
    return values


def cap(A: int, K: int) -> Fraction:
    h = A - K
    height_cap = Fraction(4 * ((1 << (h + 1)) - 1), 1)
    support_cap = 8 * (Fraction(3, 2) ** (K + 1) - 1)
    return min(height_cap, support_cap)


def universal_below(B: Fraction, closed_cap: bool) -> set[Fraction]:
    """Generate U from partitions, with bounds inferred only from value < B.

    A positive entry at position j costs at least 4(3/2)^j.  Therefore the
    height of the first entry and the number of positive entries each have a
    finite bound that can be found by exact comparisons with B.
    """
    def admitted(value: Fraction) -> bool:
        return value <= B if closed_cap else value < B

    height_max = 0
    while admitted(Fraction(4 * ((1 << (height_max + 1)) - 1), 1)):
        height_max += 1

    support_max = 0
    while admitted(8 * (Fraction(3, 2) ** (support_max + 1) - 1)):
        support_max += 1

    values: set[Fraction] = set()

    def visit(prefix: tuple[int, ...], ceiling: int) -> None:
        if len(prefix) == support_max:
            value = phi(prefix)
            if admitted(value):
                values.add(value)
            return
        for entry in range(ceiling, -1, -1):
            visit(prefix + (entry,), entry)

    visit((), height_max)
    return values


def boundary_member(A: int, K: int) -> Fraction:
    """Construct the forbidden universal sequence attaining the first cap."""
    h = A - K
    bh = Fraction(4 * ((1 << (h + 1)) - 1), 1)
    bl = 8 * (Fraction(3, 2) ** (K + 1) - 1)
    if bh <= bl:
        return phi((h + 1,))
    return phi((1,) * (K + 1))


def exhaustive_prefix(max_A: int, control: str | None) -> tuple[int, int, int]:
    cells = words = prefix_values = 0
    for A in range(1, max_A + 1):
        for K in range(1, A + 1):
            B = cap(A, K)
            cell = direct_cell(A, K, wrong_anchor=control == "wrong-anchor")
            left = {value for value in cell if value < B}
            right = universal_below(B, closed_cap=control == "closed-cap")
            if left != right:
                left_only = sorted(left - right)
                right_only = sorted(right - left)
                raise CheckFailure(
                    f"prefix mismatch A={A} K={K} B={B}; "
                    f"cell_only={left_only[:1]} universal_only={right_only[:1]}"
                )
            boundary = boundary_member(A, K)
            require(boundary == B, f"boundary construction A={A} K={K}: {boundary} != {B}")
            require(boundary not in cell, f"forbidden cap entered cell A={A} K={K} B={B}")
            cells += 1
            words += len(cell)
            prefix_values += len(left)
    return cells, words, prefix_values


def corner_certificate(control: str | None) -> dict[str, Fraction | int]:
    """Recompute the corollary's load-bearing arithmetic symbolically."""
    K = 205632218873398596256
    A = 325919355854421968365
    h = A - K
    x_star = 17233559145553948757361
    t0 = 11235001691093021257301

    require(K >= 9 and h >= 8, f"corner inventory too short: K={K}, h={h}")
    ratio_cross_margin = 767 * t0 - 500 * x_star
    require(ratio_cross_margin > 0, f"window ratio margin={ratio_cross_margin}")

    # Divide all D-values by 2^K and write H=2^h.  For a rung entry
    # e_j=h-c, its H coefficient is 3^j/2^(j+1+c) and its constant
    # coefficient is -3^j/2^(j+1).  This is a formal two-term calculation,
    # so no astronomical integer is materialized.
    second_drop = 3 if control == "wrong-rung" else 4
    d0_H = Fraction(1, 2) + Fraction(3, 2 ** (2 + second_drop))
    d0_const = -Fraction(1, 2) - Fraction(3, 4)
    require(
        (d0_H, d0_const) == (Fraction(35, 64), -Fraction(5, 4)),
        f"rung D0 identity: got ({d0_H})*2^h + ({d0_const})",
    )

    lower_at_h8 = (d0_H - Fraction(267, 500)) * (1 << 8) - Fraction(9, 4)
    require(lower_at_h8 == Fraction(523, 500), f"lower margin={lower_at_h8}")
    require(lower_at_h8 > 0, f"D0 fails above target band: {lower_at_h8}")

    tail = sum((Fraction(3, 2) ** j) / 2 for j in range(2, 9))
    require(tail == Fraction(18531, 512), f"seven-tail sum={tail}")
    require(tail < 37, f"seven-tail bound={tail}")

    upper_at_h7 = Fraction(29, 64) * (1 << 7) + Fraction(3, 4) - tail
    require(upper_at_h7 == Fraction(11549, 512), f"upper margin={upper_at_h7}")
    require(upper_at_h7 > 0, f"D7 fails below height cap: {upper_at_h7}")

    support_margin_k9 = Fraction(499, 1000) - Fraction(2, 3) ** 9
    require(support_margin_k9 > 0, f"height/support cap comparison={support_margin_k9}")

    rungs = [(h, h - 4) + (1,) * r for r in range(8)]
    require(len(set(rungs)) == 8, "explicit rungs are not distinct")
    for r, sequence in enumerate(rungs):
        require(len(sequence) <= K, f"rung {r} exceeds support inventory")
        require(
            all(sequence[i] >= sequence[i + 1] for i in range(len(sequence) - 1)),
            f"rung {r} is not nonincreasing: {sequence}",
        )

    return {
        "ratio_cross_margin": ratio_cross_margin,
        "lower_margin_h8": lower_at_h8,
        "tail_over_2K": tail,
        "upper_margin_h7": upper_at_h7,
        "support_margin_k9": support_margin_k9,
        "rungs": len(rungs),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", type=int, default=14)
    parser.add_argument("--control", choices=CONTROLS)
    args = parser.parse_args()
    if not 1 <= args.max_A <= 16:
        parser.error("--max-A must lie in [1,16]")

    try:
        cells, words, prefix_values = exhaustive_prefix(args.max_A, args.control)
        margins = corner_certificate(args.control)
    except CheckFailure as error:
        if args.control:
            print(f"LOT1_CONTROL_DETECTED control={args.control}")
        else:
            print("LOT1_REFUTED_WITNESS")
        print(error)
        return 1

    if args.control:
        print(f"LOT1_CONTROL_NOT_DETECTED control={args.control}")
        return 2

    print(
        f"EXHAUSTIVE_PREFIX_OK A=1..{args.max_A} cells={cells} "
        f"distinct_cell_words={words} in_prefix_values={prefix_values}"
    )
    print(
        "CORNER_ARITHMETIC_OK "
        + " ".join(f"{key}={value}" for key, value in margins.items())
    )
    print("LOT1_REFUTATION_FAILED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
