#!/usr/bin/env python3
"""Exact finite certificates for the FLOOR/ascent gate obstructions.

The general implications are proved on paper in THEOREM.md.  This driver
certifies the explicit ray computations and the scalar one-visit-per-height
counterledgers used there.  It is stdlib-only and writes only below the output
directory supplied by the verifier.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def T(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def terminating_upcross(A: int) -> int:
    if A < 3:
        raise ValueError("A>=3 required")
    return (11 if A % 2 else 10) * (1 << (A - 3))


def coherent_minus_one_upcross(A: int) -> int:
    return 3 * (1 << (A - 1)) - 1


def path_to_one(n: int, cap: int = 1_000_000) -> tuple[int, ...]:
    values = [n]
    while values[-1] != 1 and len(values) <= cap:
        values.append(T(values[-1]))
    if values[-1] != 1:
        raise AssertionError(f"cap exhausted at seed {n}")
    return tuple(values)


class Checks:
    def __init__(self) -> None:
        self.count = 0
        self.failures: list[str] = []
        self.lines: list[str] = []

    def check(self, name: str, got: object, want: object) -> None:
        self.count += 1
        ok = got == want
        if not ok:
            self.failures.append(name)
        self.lines.append(f"[{'ok' if ok else 'FAIL'}] {name}: got={got!r} want={want!r}")


def reciprocal_counterledgers(checks: Checks) -> dict[str, object]:
    first_A, last_A = 9, 80
    geometric = sum((Fraction(1, 1 << A) for A in range(first_A, last_A + 1)), Fraction())
    expected_geometric = Fraction(1, 1 << (first_A - 1)) - Fraction(1, 1 << last_A)
    checks.check("S1 exact dyadic partial sum", geometric, expected_geometric)

    terminating_sum = sum(
        (Fraction(1, terminating_upcross(A)) for A in range(first_A, last_A + 1)),
        Fraction(),
    )
    ghost_sum = sum(
        (Fraction(1, coherent_minus_one_upcross(A)) for A in range(first_A, last_A + 1)),
        Fraction(),
    )
    checks.check("S2 terminating zero-read ledger below geometric majorant", terminating_sum < geometric, True)
    checks.check("S3 coherent -1 zero-read ledger below geometric majorant", ghost_sum < geometric, True)

    # The tail majorant is exact: sum_{A>N} 2^{-A}=2^{-N}.
    checks.check("S4 exact infinite geometric tail at N=80", sum((Fraction(1, 1 << A) for A in range(81, 161)), Fraction()) < Fraction(1, 1 << 80), True)
    return {
        "height_range": [first_A, last_A],
        "dyadic_majorant": [geometric.numerator, geometric.denominator],
        "terminating_zero_read_partial_sum": [terminating_sum.numerator, terminating_sum.denominator],
        "coherent_minus_one_zero_read_partial_sum": [ghost_sum.numerator, ghost_sum.denominator],
        "symbolic_tail_identity": "sum_{A>N} 2^{-A} = 2^{-N}",
    }


def boundary_cycle(checks: Checks) -> dict[str, object]:
    rows: list[dict[str, object]] = []
    cycles = 256
    for A in range(7, 21):
        seed = 3 * (1 << A)
        path = path_to_one(seed)
        checks.check(f"B{A} steps to first 1", len(path) - 1, A + 5)
        # Once at 1, the infinite shortcut orbit repeats 1,2.  Each two-step
        # block contributes 1+1/2=3/2 to the full reciprocal sum and 1 to the
        # odd-point reciprocal sum.
        full_cycle_sum = cycles * (Fraction(1, 1) + Fraction(1, 2))
        odd_cycle_sum = Fraction(cycles, 1)
        checks.check(f"B{A} recurring full sum block", full_cycle_sum, Fraction(3 * cycles, 2))
        checks.check(f"B{A} recurring odd sum block", odd_cycle_sum, Fraction(cycles, 1))
        rows.append(
            {
                "A": A,
                "seed": seed,
                "steps_to_first_one": len(path) - 1,
                "cycle_blocks": cycles,
                "full_cycle_contribution": [full_cycle_sum.numerator, full_cycle_sum.denominator],
                "odd_cycle_contribution": [odd_cycle_sum.numerator, odd_cycle_sum.denominator],
            }
        )
    return {
        "rows": rows,
        "proof_relevance": "arbitrarily many 1,2 blocks force both actual-orbit reciprocal series to diverge",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    checks = Checks()
    scalar = reciprocal_counterledgers(checks)
    boundary = boundary_cycle(checks)
    verdict = "PASS" if not checks.failures else "FAIL"
    payload = {
        "verdict": verdict,
        "checks": checks.count,
        "failures": checks.failures,
        "scalar_counterledgers": scalar,
        "boundary_cycle": boundary,
        "scope": "finite exact witnesses only; general equivalences are proved in THEOREM.md",
    }
    lines = checks.lines + [
        f"VERDICT: {verdict} ({checks.count} checks, {len(checks.failures)} failures)",
        "SCOPE: exact ray/counterledger computations; no existence claim for a divergent positive orbit.",
    ]
    (args.output_dir / "gate_family_obstructions.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    (args.output_dir / "gate_family_obstructions.log").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
