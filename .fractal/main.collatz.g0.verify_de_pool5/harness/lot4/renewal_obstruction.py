#!/usr/bin/env python3
"""Independent exact audit of Theorem R, DE(b), and the 2-tail wall."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

from exact import (
    certified_ladder,
    cond3_fails,
    convergents,
    fib,
    g_holds,
    log2_integer_bounds,
    n_value,
    w_holds,
)


GAMMA = Fraction(133, 10)
LOG3_UPPER = Fraction(8, 5)
LOW_RUN_SLOPE = LOG3_UPPER * (1 + GAMMA)
TOTAL_M_SLOPE = LOW_RUN_SLOPE + 4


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


def largest_integer_strictly_below(value: Fraction) -> int:
    """Largest integer m with m<value."""
    ceiling = -((-value.numerator) // value.denominator)
    return ceiling - 1


def theorem_r_w2_reach(
    p: list[int], q: list[int], r: int
) -> int:
    """Certify the exact largest m allowed by Theorem R's displayed bound."""
    n = n_value(p, r)
    log_lo, log_hi = log2_integer_bounds(q[r + 1])
    # N/4 > gamma log(q) + c1(m-1)+4m+2
    # iff m < (N/4-gamma log(q)-2+c1)/(c1+4).
    x_lo = (
        Fraction(n, 4) - GAMMA * log_hi - 2 + LOW_RUN_SLOPE
    ) / TOTAL_M_SLOPE
    x_hi = (
        Fraction(n, 4) - GAMMA * log_lo - 2 + LOW_RUN_SLOPE
    ) / TOTAL_M_SLOPE
    low_answer = largest_integer_strictly_below(x_lo)
    high_answer = largest_integer_strictly_below(x_hi)
    if low_answer != high_answer:
        raise ArithmeticError(
            f"Theorem-R reach undecided at r={r}: "
            f"{low_answer} versus {high_answer}"
        )
    return low_answer


def theorem_r_holds(
    p: list[int], q: list[int], r: int, j: int
) -> bool:
    """Decide Theorem R's displayed sufficient inequality rigorously."""
    m = j - r
    log_lo, log_hi = log2_integer_bounds(q[r + 1])
    lower = (
        GAMMA * log_lo
        + LOW_RUN_SLOPE * (m - 1)
        + 4 * m
        + 2
    )
    upper = (
        GAMMA * log_hi
        + LOW_RUN_SLOPE * (m - 1)
        + 4 * m
        + 2
    )
    n = n_value(p, r)
    if n > 4 * upper:
        return True
    if n <= 4 * lower:
        return False
    raise ArithmeticError(f"Theorem-R inequality undecided at {(r, j)}")


def guaranteed_g_reach(qbase: int, cap: int = 10_000) -> int:
    """Largest m certified by q_j>qbase*F_m>2^(m+1)."""
    answer = 0
    for m in range(1, cap + 1):
        if qbase * fib(m) > 1 << (m + 1):
            answer = m
        else:
            return answer
    raise ArithmeticError(f"G reach exceeded fixed cap {cap}")


def exact_de_b_rows(
    p: list[int], q: list[int], control: str | None
) -> tuple[dict[int, list[int]], list[int]]:
    rows: dict[int, list[int]] = {}
    for j in range(8, 118):
        cert = [
            r
            for r in range(3, j - 1)
            if w_holds(p, q, r, j) and g_holds(q, r, j)
        ]
        if control == "drop_level_8" and j == 8:
            # A real-path negative control: erase the decisive list before
            # the same all-level assertion used by the clean leg.
            cert = []
        rows[j] = cert
    cond3 = [j for j in range(8, 118) if cond3_fails(q, j)]
    return rows, cond3


def first_dead_level(
    p: list[int],
    q: list[int],
    admissible: list[int],
    low: int,
    cap: int,
) -> int:
    for j in range(low, cap + 1):
        if not any(w_holds(p, q, r, j) for r in admissible):
            return j
    raise ArithmeticError(f"no dead level through fixed cap {cap}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=("renewal_plus_one", "drop_level_8", "kill_949"),
    )
    args = parser.parse_args()
    audit = Audit()

    digits, p, q, bounds = certified_ladder()
    expected_head = [
        1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3
    ]
    audit.check(
        "Mercator certificate supplies 120 digits",
        len(digits) == 120 and digits[: len(expected_head)] == expected_head,
        f"head={digits[:18]}",
    )
    audit.check(
        "corpus rational alpha bounds",
        Fraction(3, 2) < bounds[0] < bounds[1] < Fraction(8, 5),
    )
    audit.check(
        "Theorem R coefficient assembly",
        LOW_RUN_SLOPE == Fraction(572, 25)
        and TOTAL_M_SLOPE == Fraction(672, 25),
        f"low={LOW_RUN_SLOPE}, total={TOTAL_M_SLOPE}",
    )
    # The two elementary inequalities used before the single L328 call.
    audit.check("log2(3)<8/5 by powers", 3**5 < 2**8)
    for index in range(1, len(q) - 1):
        if digits[index + 1] <= 2:
            audit.check(
                f"low-digit denominator step i={index+1}",
                q[index + 1] <= 3 * q[index],
            )

    expected = {
        8: (194, 38),
        13: (147_681, 69),
        19: (73_654_234, 99),
        23: (5_019_736_367, 121),
        30: (63_388_013_653_003, 164),
        35: (44_960_941_142_528_001, 195),
    }
    if args.control == "renewal_plus_one":
        expected[8] = (195, 38)
    for r, wanted in expected.items():
        actual = (
            theorem_r_w2_reach(p, q, r),
            guaranteed_g_reach(q[r + 1]),
        )
        audit.check(
            f"Theorem R reach row r={r}",
            actual == wanted,
            f"actual={actual}, expected={wanted}",
        )

    # Soundness at the page's exact stated finite scope.  The natural depth is
    # immediately before the last renewal digit in the certified prefix.
    theorem_rows = 0
    unsound: list[tuple[int, int]] = []
    exact_rows = 0
    for j in range(8, 118):
        renewal_positions = [
            index for index in range(1, j + 1) if digits[index] >= 3
        ]
        if not renewal_positions:
            continue
        r = renewal_positions[-1] - 1
        if r < 3 or j < r + 2:
            continue
        low_run = all(digits[i] <= 2 for i in range(r + 2, j + 1))
        theorem = (
            low_run
            and theorem_r_holds(p, q, r, j)
            and g_holds(q, r, j)
        )
        exact = w_holds(p, q, r, j) and g_holds(q, r, j)
        theorem_rows += int(theorem)
        exact_rows += int(exact)
        if theorem and not exact:
            unsound.append((r, j))
    audit.check(
        "Theorem R never certifies an exact W/G refusal on j=8..117",
        not unsound,
        f"theorem={theorem_rows}, exact={exact_rows}, unsound={unsound}",
    )

    rows, cond3 = exact_de_b_rows(p, q, args.control)
    missing = [j for j, cert in rows.items() if not cert]
    audit.check(
        "all 110 levels j=8..117 have an exact W/G depth",
        len(rows) == 110 and not missing,
        f"missing={missing[:10]}",
    )
    audit.check(
        "all 68 Cond_3-failing levels are covered",
        len(cond3) == 68 and all(rows[j] for j in cond3),
        f"count={len(cond3)}",
    )
    multiplicities = [len(cert) for cert in rows.values()]
    audit.check(
        "certificate multiplicity range",
        min(multiplicities) == 1 and max(multiplicities) == 42,
        f"range={min(multiplicities)}..{max(multiplicities)}",
    )

    # Build the beta_n ladders from the independently certified digits.  The
    # algebraic tail identity is checked at every generated tail depth.
    expected_counts = {10: 2, 12: 2, 15: 3, 20: 5, 30: 11, 60: 23, 120: 44}
    for prefix_length, wanted_count in expected_counts.items():
        beta_digits = digits[:prefix_length] + [2] * 180
        pb, qb = convergents(beta_digits)
        first_tail_r = prefix_length - 1
        tail_negative = all(
            n_value(pb, r) < 0
            and n_value(pb, r) == -pb[r] + pb[r - 1] - 21
            for r in range(first_tail_r, len(pb) - 1)
        )
        admissible = [
            r for r in range(3, len(pb) - 1) if n_value(pb, r) >= 0
        ]
        a_bound = max(beta_digits)
        dominated = a_bound + 2 <= 360
        audit.check(
            f"2-tail obstruction prefix n={prefix_length}",
            tail_negative
            and len(admissible) == wanted_count
            and all(r < prefix_length for r in admissible)
            and dominated,
            f"A+2={a_bound+2}, admissible={admissible}",
        )

    beta_digits = digits[:10] + [2] * 1_200
    pb, qb = convergents(beta_digits)
    admissible = [
        r for r in range(3, len(pb) - 1) if n_value(pb, r) >= 0
    ]
    dead = first_dead_level(
        pb, qb, admissible, max(admissible) + 2, 1_100
    )
    expected_dead = 949 if args.control == "kill_949" else 950
    audit.check(
        "explicit first killing level j*(10)",
        admissible == [6, 8] and dead == expected_dead,
        f"admissible={admissible}, first_dead={dead}",
    )
    r, j = 8, 950
    exponent = n_value(pb, r)
    right_base = qb[j] * (qb[j] + qb[j + 1]) * 9 ** (j - r - 2)
    left_bits = exponent + (qb[r + 1] ** 4).bit_length()
    right_bits = (right_base**4).bit_length()
    audit.check(
        "n=10 killing comparison is exact and Cond_3 fails",
        not w_holds(pb, qb, r, j)
        and qb[j] - 3 * qb[j - 1] < 0
        and (left_bits, right_bits) == (21_600, 21_609),
        f"bits={left_bits}/{right_bits}",
    )

    print(
        "SUMMARY: "
        f"failures={len(audit.failures)}, "
        f"theorem_R_rows={theorem_rows}, exact_WG_rows={exact_rows}, "
        f"DEb_levels={len(rows)}, Cond3_failures={len(cond3)}, "
        f"jstar10={dead}"
    )
    if audit.failures:
        print("FAILED LABELS:", audit.failures)
        return 1
    print("RENEWAL/OBSTRUCTION EXACT LEG PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
