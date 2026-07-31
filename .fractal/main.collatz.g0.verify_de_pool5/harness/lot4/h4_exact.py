#!/usr/bin/env python3
"""Independent exact audit of the level-free H4 deletion mathematics."""

from __future__ import annotations

import argparse
import sys

from exact import (
    certified_ladder,
    g_holds,
    matching_continuant_mod,
    mechanical_height,
    v2,
    w_holds,
)


PAIRS = ((6, 8), (6, 9), (8, 10), (8, 11), (8, 12), (8, 13))


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        print(
            f"[{'PASS' if condition else 'FAIL'}] {label}"
            + (f" — {detail}" if detail else "")
        )
        if not condition:
            self.failures.append(label)


def shape_inventory(
    r: int,
    j: int,
    p: list[int],
    q: list[int],
    alpha,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]], int]:
    heights = [mechanical_height(s, alpha) for s in range(q[j])]
    b = p[r + 1] + p[r] - 2
    first: list[tuple[int, int]] = []
    second: list[tuple[int, int]] = []
    for seam in range(1, q[j]):
        for direction in (1, -1):
            value = heights[seam] - (1 if direction == -1 else 0)
            if value == b:
                first.append((seam, direction))
            if value == b + p[r]:
                second.append((seam, direction))
    m = j - r
    nu = 0 if m % 2 else q[r]
    tau = q[j] - 1 - nu
    floor = heights[tau] - 1 - b
    return first, second, floor


def valuation_row(
    digits: list[int],
    p: list[int],
    q: list[int],
    r: int,
    j: int,
    wrong_sign: bool,
) -> tuple[bool, int, int]:
    pr, qr = p[r], q[r]
    exponent_bound = 2 * pr + 1
    modulus = 1 << exponent_bound
    k = matching_continuant_mod(digits, p, q, r, j, modulus)
    full_modulus = 1 << p[r + 1]
    full_k = matching_continuant_mod(
        digits, p, q, r, j, full_modulus
    )
    congruence = (
        full_k - pow(3, q[j] - q[r + 1], full_modulus)
    ) % full_modulus == 0

    exponent = q[j] - q[r + 1]
    q1 = exponent - qr
    q2 = exponent - 2 * qr
    sigma = -1 if r % 2 == 0 else 1
    second_sign = -sigma if wrong_sign else sigma
    dr = ((1 << pr) - pow(3, qr, modulus)) % modulus
    x = (sigma * (k + dr * pow(3, q1, modulus))) % modulus
    y = (
        x
        + second_sign
        * dr
        * pow(2, pr, modulus)
        * pow(3, q2, modulus)
    ) % modulus
    if x == 0 or y == 0:
        raise ArithmeticError(f"valuation modulus exhausted at {(r, j)}")
    return congruence, v2(x), v2(y)


def low_tie_census(alpha, relaxed_validity: bool) -> tuple[int, int, bool]:
    """Enumerate the literal first-1,200-seam level-9 census."""
    last = 1_200
    heights = [mechanical_height(s, alpha) for s in range(last + 1)]
    word = [
        heights[s] - heights[s - 1] for s in range(1, last + 1)
    ]
    by_value: dict[int, list[tuple[int, int]]] = {}
    for seam in range(1, last + 1):
        for direction in (1, -1):
            value = heights[seam] - (1 if direction == -1 else 0)
            by_value.setdefault(value, []).append((seam, direction))

    formal = 0
    valid = 0
    all_adjacent_pattern = True
    floor = -1 if relaxed_validity else 1
    for entries in by_value.values():
        for left_index, (s1, d1) in enumerate(entries):
            for s2, d2 in entries[left_index + 1 :]:
                if s1 >= s2:
                    continue
                formal += 1
                pattern = (
                    s2 == s1 + 1
                    and d1 == 1
                    and d2 == -1
                    and word[s1] == 1
                )
                all_adjacent_pattern &= pattern
                changes: dict[int, int] = {}
                for seam, direction in ((s1, d1), (s2, d2)):
                    changes[seam - 1] = (
                        changes.get(seam - 1, 0) + direction
                    )
                    changes[seam] = changes.get(seam, 0) - direction
                letter_valid = all(
                    word[index] + delta >= floor
                    for index, delta in changes.items()
                )
                valid += int(letter_valid)
    return formal, valid, all_adjacent_pattern


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=("wrong_sign", "exception_uniform", "admit_invalid_ties"),
    )
    args = parser.parse_args()
    audit = Audit()
    digits, p, q, alpha = certified_ladder()

    valuation_summary: list[tuple[int, int, int, int]] = []
    for r, j in PAIRS:
        congruence, vx, vy = valuation_row(
            digits,
            p,
            q,
            r,
            j,
            wrong_sign=args.control == "wrong_sign",
        )
        audit.check(
            f"full K congruence {(r, j)}",
            congruence,
            f"modulus exponent p_{r+1}={p[r+1]}",
        )
        audit.check(
            f"two exact block valuations {(r, j)}",
            (vx, vy) == (p[r], 2 * p[r]),
            f"actual=({vx},{vy}), expected=({p[r]},{2*p[r]})",
        )
        valuation_summary.append((r, j, vx, vy))

        first, second, floor = shape_inventory(r, j, p, q, alpha)
        sigma = -1 if r % 2 == 0 else 1
        first_expected = [(q[r + 1] + q[r] - 1, sigma)]
        second_expected = [(q[r + 1] + 2 * q[r] - 1, sigma)]
        audit.check(
            f"unique b-height shape {(r, j)}",
            first == first_expected,
            f"actual={first}",
        )
        audit.check(
            f"unique b+p_r height shape {(r, j)}",
            second == second_expected,
            f"actual={second}",
        )
        audit.check(
            f"last-term floor {(r, j)}",
            floor > 2 * p[r],
            f"floor={floor}, 2p_r={2*p[r]}",
        )

    # The actual low-slice exception, including exact threshold minimality.
    r, j = 13, 15
    b = p[r + 1] + p[r] - 2
    conductor = abs((1 << p[j]) - 3 ** q[j])
    k = 3 ** q[r]  # m=2 and a_j=1, so A_j=3^{q_r}.
    threshold = 190_555

    def threshold_predicate(value: int) -> bool:
        return (
            3 ** (value + 1) * conductor
            > (1 << (b + 5)) * k
        )

    minimal = (
        threshold_predicate(threshold)
        and not threshold_predicate(threshold - 1)
    )
    tau = q[r + 1] - 1
    floor = mechanical_height(tau, alpha) - 1 - b
    if args.control == "exception_uniform":
        floor_ok = floor > 2 * p[r]
    else:
        floor_ok = floor == -p[r] < 0
    exception_ok = (
        digits[j] == 1
        and w_holds(p, q, r, j)
        and g_holds(q, r, j)
        and minimal
        and 3 * threshold <= q[j] - 2
        and threshold + 2 <= tau <= q[j] - 1
        and floor_ok
    )
    audit.check(
        "actual (13,15) H4-false selector exception",
        exception_ok,
        f"A={threshold}, 3A={3*threshold}, q_j-2={q[j]-2}, "
        f"floor={floor}",
    )

    formal, valid, pattern = low_tie_census(
        alpha, args.control == "admit_invalid_ties"
    )
    audit.check(
        "literal 1,200-seam low-tie census",
        formal == 498 and valid == 0 and pattern,
        f"formal={formal}, letter_valid={valid}, "
        f"all_adjacent_pattern={pattern}",
    )

    # The first branch is vacuous in the low slice because E_tau<b.
    audit.check(
        "low-slice u1=b branch is vacuous",
        mechanical_height(tau, alpha) < b,
        f"E_tau={mechanical_height(tau, alpha)}, b={b}",
    )

    print(
        "SUMMARY: "
        f"pairs={len(PAIRS)}, valuations={valuation_summary}, "
        f"exception_A={threshold}, formal_ties={formal}, "
        f"valid_ties={valid}, failures={len(audit.failures)}"
    )
    if audit.failures:
        print("FAILED LABELS:", audit.failures)
        return 1
    print("H4 EXACT LEG PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
