#!/usr/bin/env python3
"""Exact rational audit of the adjacent-window DE(a) derivation."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

from exact import fib, mercator_reciprocal_bounds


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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=("target_21000", "pretend_plus2_exact")
    )
    args = parser.parse_args()
    audit = Audit()

    gamma = Fraction(133, 10)
    q_coefficient = gamma * (1 + gamma) - 1
    d_coefficient = gamma * q_coefficient
    constant_before_epsilon = (
        1 + (2 + gamma) * 9 + q_coefficient * 10
    )
    constant_total = constant_before_epsilon + 8 + Fraction(3, 100)
    audit.check(
        "race constant gamma(1+gamma)-1",
        q_coefficient == Fraction(18_919, 100),
        f"value={q_coefficient}",
    )
    audit.check(
        "post-substitution log coefficient",
        d_coefficient == Fraction(2_516_227, 1_000),
        f"value={d_coefficient}",
    )
    audit.check(
        "assembled constants",
        constant_before_epsilon == Fraction(10_153, 5)
        and constant_total == Fraction(203_863, 100),
        f"before={constant_before_epsilon}, total={constant_total}",
    )

    d0 = 1 << 17
    f27 = fib(27)
    lower_at_d0 = (
        Fraction(d0, 2)
        - 17 * d_coefficient
        - constant_total
    )
    target = 21_000 if args.control == "target_21000" else 20_000
    audit.check(
        "Fibonacci endpoint",
        f27 == 196_418 and f27 > d0,
        f"F_27={f27}, 2^17={d0}",
    )
    audit.check(
        "monotonicity certificate",
        4 * d_coefficient < d0,
        f"4c={4*d_coefficient}",
    )
    audit.check(
        "Delta endpoint clears target",
        lower_at_d0 == Fraction(20_721_511, 1_000)
        and lower_at_d0 > target,
        f"f(2^17)={lower_at_d0}, target={target}",
    )

    # Replace the page's decimal log_2(ln 2) line by exact rational chains.
    ln2_lo, ln2_hi = mercator_reciprocal_bounds(2, 16)
    s2_elementary = (
        Fraction(2, 3) < ln2_lo
        and ln2_hi < Fraction(3, 4)
        and 3**5 < 2**8
    )
    # log_2(3/4)+1/5 = alpha-9/5 < -1/5 < -3/100;
    # log_2(2/3)-1/5 = 4/5-alpha > -4/5 > -103/100.
    upper_offset_chain = (
        Fraction(8, 5) - Fraction(9, 5)
        < -Fraction(3, 100)
    )
    lower_offset_chain = (
        Fraction(4, 5) - Fraction(8, 5)
        > -Fraction(103, 100)
    )
    audit.check(
        "self-contained S2 exact replacement",
        s2_elementary and upper_offset_chain and lower_offset_chain,
        f"ln2 in ({ln2_lo},{ln2_hi})",
    )

    # The exact normalized F0 family has one extra power of 2 relative to the
    # obsolete prose form.  The commissioned witness distinguishes them.
    k, b, conductor, e_a = 1, 10, 17, 8
    obsolete_four_times = 4 * k * (1 << (b - e_a))
    exact_four_times = 4 * k * (1 << (b - e_a + 1))
    plus2_passes = obsolete_four_times < conductor
    exact_fails = exact_four_times >= conductor
    if args.control == "pretend_plus2_exact":
        exact_fails = not exact_fails
    audit.check(
        "exact +3 F0 endpoint distinguishes obsolete +2",
        plus2_passes and exact_fails,
        f"obsolete={obsolete_four_times}<17, exact={exact_four_times}>=17",
    )

    # The two threshold-width branches are strict consequences of delta>20000.
    delta_edge = Fraction(20_000)
    case_x_ge_1_edge = delta_edge - Fraction(20, 3)
    case_x_lt_1_edge = delta_edge / 2 - 4
    audit.check(
        "two seam-width cases",
        case_x_ge_1_edge > 19_993
        and case_x_lt_1_edge == 9_996,
        f"edges={case_x_ge_1_edge}, {case_x_lt_1_edge}",
    )
    # C<=q_j-3 uses 1/q_{j+1}<=1/5 and alpha<8/5 exactly.
    audit.check(
        "seam endpoint constants",
        Fraction(9, 5) / Fraction(8, 5) == Fraction(9, 8)
        and Fraction(9, 8) > 1,
    )

    print(
        "SUMMARY: "
        f"q_coefficient={q_coefficient}, "
        f"d_coefficient={d_coefficient}, "
        f"constant={constant_total}, endpoint={lower_at_d0}, "
        f"failures={len(audit.failures)}"
    )
    if audit.failures:
        print("FAILED LABELS:", audit.failures)
        return 1
    print("DELTA EXACT LEG PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
