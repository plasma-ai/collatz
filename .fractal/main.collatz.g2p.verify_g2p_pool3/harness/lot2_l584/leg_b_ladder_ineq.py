#!/usr/bin/env python3
"""Stern--Brocot and certified-series audit of L584 D+/Theorem C.

Unlike the author's typed ladder plus determinant/recursion certificate, this
leg discovers the convergents by walking the Stern--Brocot path to log_2(3).
Every side decision is the integer comparison 3^q ? 2^h.  The ln(2) lower
inequality is checked against an exact rational upper enclosure obtained from
the atanh(1/3) series.  No floating point or target code is used.
"""

from __future__ import annotations

import argparse
import subprocess
from fractions import Fraction
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGET = "math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md"
TARGET_BLOB = "2bfa9911735c9590103019a367bfb8341481c186"

CLAIMED = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
    (50508, 31867),
    (125743, 79335),
    (176251, 111202),
    (301994, 190537),
]


def bind(root: Path) -> None:
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{TARGET}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != TARGET_BLOB:
        raise AssertionError(f"frozen L584 card mismatch: got {got}, want {TARGET_BLOB}")
    print(f"PASS frozen input: {PIN}:{TARGET} -> {got}")


def side(h: int, q: int) -> int:
    """+1 below log2(3), -1 above, using exact powers."""
    return 1 if 3**q > 1 << h else -1


def stern_brocot_convergents(max_h: int) -> list[tuple[int, int]]:
    """Discover convergents as endpoints of direction runs on the SB path."""
    lower = (1, 1)
    upper = (2, 1)
    result = [lower, upper]
    last_side: int | None = None
    previous_mediant: tuple[int, int] | None = None
    # max_h is a hard command-line cap.  One extra direction change is needed
    # to certify the final convergent below the cap.
    while max(lower[0], upper[0]) <= 2 * max_h:
        mediant = (lower[0] + upper[0], lower[1] + upper[1])
        current_side = side(*mediant)
        if last_side is not None and current_side != last_side:
            assert previous_mediant is not None
            result.append(previous_mediant)
            if previous_mediant[0] > max_h:
                break
        if current_side > 0:
            lower = mediant
        else:
            upper = mediant
        last_side = current_side
        previous_mediant = mediant
    return result


def ln2_enclosure(terms: int) -> tuple[Fraction, Fraction]:
    """Exact enclosure from ln2 = 2 sum 1/((2k+1)3^(2k+1))."""
    lower = 2 * sum(
        (Fraction(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(terms)),
        Fraction(0),
    )
    # Replace every remaining denominator (2k+1) by (2*terms+1), then sum
    # the geometric series.  The inequality is strict.
    tail_upper = Fraction(9, 4 * (2 * terms + 1) * 3 ** (2 * terms + 1))
    return lower, lower + tail_upper


def b_safe(h: int, q: int, hp: int, qp: int) -> tuple[int, int]:
    m = qp * ((1 << (hp - 2)) - 2 * q)
    if m <= 1:
        raise AssertionError(f"({h},{q}) has M={m} <= 1")
    return (m - 1).bit_length() - 1, m


def exact_rotation_max(h: int, q: int) -> int:
    """Compute c_max directly from all rotations of the defining mid profile."""
    profile = [
        (2 * q * (n + 1) - 1) // (2 * h)
        - (2 * q * n - 1) // (2 * h)
        for n in range(h)
    ]
    best = 0
    for r in range(h):
        rotation = profile[r:] + profile[:r]
        positions = [j for j, bit in enumerate(rotation) if bit]
        value = sum(
            3 ** (q - 1 - i) * (1 << j) for i, j in enumerate(positions)
        )
        best = max(best, value)
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--max-h", required=True, type=int)
    parser.add_argument("--ln2-terms", required=True, type=int)
    args = parser.parse_args()
    root = args.root.resolve()
    bind(root)

    found = stern_brocot_convergents(args.max_h)
    expected = [x for x in CLAIMED if x[0] <= args.max_h]
    if found[: len(expected)] != expected:
        raise AssertionError(f"Stern--Brocot ladder {found} != claimed prefix {expected}")
    print(
        f"PASS Stern--Brocot discovery: {len(expected)} convergents through "
        f"{expected[-1]} (no typed recurrence used)"
    )

    _ln2_lo, ln2_hi = ln2_enclosure(args.ln2_terms)
    tested = 0
    supers: list[tuple[int, int, int, int, int]] = []
    for i, (h, q) in enumerate(expected[:-1]):
        if side(h, q) < 0:
            continue
        hp, qp = expected[i + 1]
        d = 3**q - (1 << h)
        # D < 2^h/q'.
        if not d * qp < 1 << h:
            raise AssertionError(f"({h},{q}) D+ upper inequality failed")
        # (ln2/2) 2^h/q' < D, certified by 2Dq'/2^h > ln2_hi > ln2.
        if not Fraction(2 * d * qp, 1 << h) > ln2_hi:
            raise AssertionError(f"({h},{q}) D+ lower inequality failed")
        print(f"PASS ({h},{q}) certified D+ sandwich")
        tested += 1

        if hp >= 8:
            b, m = b_safe(h, q, hp, qp)
            n_len = h + hp - 2
            c_upper = q * 3**q
            if not d * (1 << b) + c_upper < 1 << n_len:
                raise AssertionError(f"({h},{q}) Theorem C failed at B_safe={b}")
            if b < hp - 2:
                raise AssertionError(f"({h},{q}) B_safe={b} < h'-2")
            supers.append((h, q, hp, qp, b))
            next_fires = d * (1 << (b + 1)) + c_upper < 1 << n_len
            print(
                f"PASS ({h},{q}) Theorem C at B_safe={b}, "
                f"B_safe>=h'-2; conservative B_safe+1 fires={next_fires}"
            )

    if tested == 0:
        raise AssertionError("no supercritical rung tested")

    expected_entering = {
        (19, 12): 67,
        (84, 53): 490,
        (1054, 665): 24737,
    }
    for i, (h, q) in enumerate(expected[:-2]):
        hp, qp = expected[i + 1]
        hpp, _qpp = expected[i + 2]
        if side(h, q) < 0 or (h, q) not in expected_entering:
            continue
        n_len = h + hp - 2
        lam = n_len + hpp + hp - 1
        _b, m = b_safe(h, q, hp, qp)
        # The displayed M-form is a simple sufficient condition.  The card's
        # three "exact points" use the stronger cleared Theorem-A inequality
        # with L363's c_max < q*3^q budget, as the frozen author leg does.
        d = 3**q - (1 << h)
        c_upper = q * 3**q
        entering_exact = 0
        while (
            d * (3 * (1 << (entering_exact + 1)) + lam + 1) + c_upper
            < 1 << n_len
        ):
            entering_exact += 1
        rhs = m - 1 - (lam + 1)
        entering_m_form = 0
        while 3 * (1 << (entering_m_form + 1)) <= rhs:
            entering_m_form += 1
        if entering_exact != expected_entering[(h, q)]:
            raise AssertionError(
                f"({h},{q}) entering ceiling {entering_exact}, "
                f"want {expected_entering[(h,q)]}"
            )
        # The upper-budget boundary happens to be the true boundary at these
        # three advertised rows.  Check that with the actual maximum rather
        # than accepting the author's word "exact" from its strict upper bound.
        c_actual = exact_rotation_max(h, q)
        entering_actual = 0
        while (
            d * (3 * (1 << (entering_actual + 1)) + lam + 1) + c_actual
            < 1 << n_len
        ):
            entering_actual += 1
        if entering_actual != expected_entering[(h, q)]:
            raise AssertionError(
                f"({h},{q}) actual-c_max entering ceiling {entering_actual}, "
                f"want {expected_entering[(h,q)]}"
            )
        print(
            f"PASS ({h},{q}) actual-c_max entering ceiling b={entering_actual}; "
            f"upper-budget ceiling={entering_exact}, simpler M-form={entering_m_form}"
        )

    # Named mutation: increasing the guaranteed B_safe by one is false at the
    # first h'=8 boundary.
    h, q, hp, qp = 3, 2, 8, 5
    d = 3**q - (1 << h)
    n_len = h + hp - 2
    b, _m = b_safe(h, q, hp, qp)
    mutated_boundary = d * (1 << (b + 1)) + q * 3**q < 1 << n_len
    if mutated_boundary:
        raise AssertionError("B_safe+1 mutation unexpectedly fired")
    print(
        "PASS failing input named: at (3,2), raising the guaranteed ceiling "
        "from B_safe=8 to B_safe+1=9 makes the cleared Theorem-C inequality fail"
    )
    print(
        f"ALL PASS: {tested} D+ rungs and {len(supers)} Theorem-C boundary rungs"
    )


if __name__ == "__main__":
    main()
