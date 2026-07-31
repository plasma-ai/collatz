#!/usr/bin/env python3
"""Independent repaired-card audit for frozen L612.

The verdict-bearing check compares L612's literal carrier-standing sentences
with both the frozen and filing-time ledgers.  Separate exact checks rederive
the B_{K_epsilon} scale and generate the standing boundary hops by a
closed-form endpoint formula.  No author evidence is imported.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


NODE = Path(".fractal/main.collatz.g1.verify_regrade_wave")
BOUNDARY_EXPONENTS = (64, 257, 1024, 2000)
BOUNDARY_OFFSETS = (1, 3, 5)


def ledger_tier(path: Path, claim_id: str) -> str:
    prefix = f"| {claim_id} |"
    rows = [line for line in path.read_text().splitlines() if line.startswith(prefix)]
    if len(rows) != 1:
        raise AssertionError(f"expected one {claim_id} row in {path}, got {len(rows)}")
    # Statements themselves may contain escaped Markdown vertical bars, so
    # parse the six fixed fields from the right rather than splitting the row.
    columns = rows[0].rsplit("|", 6)
    if len(columns) != 7:
        raise AssertionError(f"unexpected ledger row shape for {claim_id}")
    return columns[3].strip()


def ceil_fraction(value: Fraction) -> int:
    return (value.numerator + value.denominator - 1) // value.denominator


def log_bound_exponent(width: int) -> int:
    n = 2 * width + 1
    return (6 * n) ** (3 * n) * (n + 1)


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


def boundary_identity(source: int, carry_sign: int) -> bool:
    d = v2(source + 1)
    m = (source + 1) >> d
    run_end = 3**d * m - 1
    g = v2(run_end)
    target = run_end >> g
    d_next = v2(target + 1)
    m_next = (target + 1) >> d_next
    left = m_next * 2 ** (d_next + g)
    right = m * 3**d + carry_sign * (2**g - 1)
    return left == right


def run(args: argparse.Namespace) -> int:
    card = args.card.read_text()
    pinned = ledger_tier(args.pinned_ledger, "L580")
    live = ledger_tier(args.live_ledger, "L580")
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, condition: bool, detail: str) -> None:
        checks.append((name, bool(condition), detail))
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    stale_sentences = (
        "read live at their rows (both tier 0)" in card
        and "L580(b) is an out-of-batch tier-0 carrier" in card
    )
    if args.mutation == "reconcile-standing":
        stale_sentences = False
    check(
        "literal_standing_contradiction_reproduced",
        stale_sentences and pinned == live and pinned != "0",
        f"card_claims_tier0={stale_sentences}, pinned_L580={pinned}, live_L580={live}",
    )

    epsilon_rows = []
    modulus_ok = True
    for epsilon in (
        Fraction(1),
        Fraction(3, 4),
        Fraction(1, 2),
        Fraction(1, 10),
    ):
        k = ceil_fraction(Fraction(2, 1) / epsilon)
        epsilon_rows.append(f"epsilon={epsilon}:K={k}")
        modulus_ok &= k >= 2
    span_at_one = 1 if args.mutation == "shrink-modulus" else 2
    log_b1 = log_bound_exponent(1)
    log_b2 = log_bound_exponent(span_at_one)
    modulus_ok &= (
        span_at_one == 2
        and log_b1 == 793_437_161_472
        and log_b2 == 86_093_442_000_000_000_000_000
        and log_b2 > log_b1
    )
    check(
        "repaired_BKepsilon_scale",
        modulus_ok,
        "; ".join(epsilon_rows)
        + f"; span_at_epsilon1={span_at_one}; logB1={log_b1}; logBspan={log_b2}",
    )

    density_ok = True
    density_rows = 0
    for epsilon in (Fraction(1), Fraction(1, 2), Fraction(1, 10)):
        k = ceil_fraction(Fraction(2, 1) / epsilon)
        for budget in (0, 1, 17, 1000):
            n0 = ceil_fraction(Fraction(2 * (budget + 1), 1) / epsilon)
            upper = Fraction(1, k + 1) + Fraction(budget + 1, n0)
            density_ok &= upper < epsilon
            density_rows += 1
    check(
        "uniform_window_modulus_inequality",
        density_ok,
        f"{density_rows} exact Fraction rows",
    )

    carry_sign = -1 if args.mutation == "carry-sign" else 1
    boundary_ok = True
    first_failure = "none"
    rows = 0
    for exponent in BOUNDARY_EXPONENTS:
        for offset in BOUNDARY_OFFSETS:
            rows += 1
            holds = boundary_identity(2**exponent - offset, carry_sign)
            if boundary_ok and not holds:
                first_failure = f"2^{exponent}-{offset}"
            boundary_ok &= holds
    check(
        "standing_boundary_hop_identity",
        boundary_ok,
        f"rows={rows}, carry_sign={carry_sign}, first_failure={first_failure}",
    )

    all_pass = all(ok for _, ok, _ in checks)
    print("arithmetic: int and fractions.Fraction only")
    print(
        "disjoint route: direct card/ledger entailment + exact modulus algebra "
        "+ closed-form endpoint generation"
    )
    print(f"checks: {sum(ok for _, ok, _ in checks)}/{len(checks)}")
    print(
        "REFUTATION_REPRODUCED"
        if all_pass
        else "RESULT FAIL"
    )
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--card",
        type=Path,
        default=NODE
        / "tmp/pin/math/g1_tower/L612_low_low_hop_census/_index.md",
    )
    parser.add_argument(
        "--pinned-ledger",
        type=Path,
        default=NODE / "tmp/pin/math/lemmas.md",
    )
    parser.add_argument(
        "--live-ledger",
        type=Path,
        default=NODE / "tmp/harness_runs/live_ledger_73_2.md",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "reconcile-standing", "shrink-modulus", "carry-sign"),
        default="none",
    )
    return parser.parse_args()


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
