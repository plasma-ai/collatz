#!/usr/bin/env python3
"""Exact finite checks for L698, the pair-multiplicity threshold.

The optional positional argument is the JSON destination; default is
``output/report.json`` beside this file.  Only arbitrary-precision integers
are used.  Exit 0 means all finite checks passed; the quantified asymptotic
classification is proved in ``../_proof.md``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


CHECKS: list[dict[str, object]] = []


def check(name: str, condition: bool, detail: object) -> None:
    CHECKS.append({"name": name, "passed": bool(condition), "detail": detail})


def first_anchor_deficits(D: int, g: int, k: int, m_max: int) -> list[dict[str, int]]:
    """Build the affine numerator and record exact first-anchor deficits.

    With ``T^t(x)=(3^O*x+C)/2^t``, an all-one block of length ``d`` sends
    ``C`` to ``3^d*C + 2^t*(3^d-2^d)``.  A zero block changes only ``t``.
    Thus this routine rebuilds the schedule rather than relabelling a proxy.
    """

    t = 0
    ones = 0
    carry = 0
    rows: list[dict[str, int]] = []
    for m in range(m_max + 1):
        d = D << m
        scale3 = 3**ones
        lam = scale3 + carry
        rows.append(
            {
                "m": m,
                "start": t,
                "ones": ones,
                "delta_hat": scale3.bit_length() - 1 - t - d,
                "delta_exact": lam.bit_length() - 1 - t - d,
                "S_numerator": carry,
                "S_denominator": scale3,
            }
        )
        for _ in range(k):
            carry = (3**d) * carry + (1 << t) * (3**d - 2**d)
            ones += d
            t += d + g
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "report",
        nargs="?",
        default=str(Path(__file__).parent / "output" / "report.json"),
    )
    args = parser.parse_args()

    table = []
    threshold_ok = True
    for k in range(1, 65):
        criterion = 3**k > 2 ** (k + 1)
        good = criterion == (k >= 2)
        threshold_ok &= good
        table.append(
            {
                "k": k,
                "3^k": 3**k,
                "2^(k+1)": 2 ** (k + 1),
                "criterion": criterion,
                "k_ge_2": k >= 2,
                "ok": good,
            }
        )
    check("criterion_3pow_k_gt_2pow_k_plus_1_iff_k_ge_2", threshold_ok, table)

    witnesses = []
    witness_ok = True
    for D in (1, 2, 3):
        for g in (1, 2, 3, 5):
            single_rows = first_anchor_deficits(D, g, 1, 12)[4:]
            doubled_rows = first_anchor_deficits(D, g, 2, 12)[4:]
            single = [row["delta_exact"] for row in single_rows]
            doubled = [row["delta_exact"] for row in doubled_rows]
            single_falls = all(a > b for a, b in zip(single[-4:], single[-3:])) and single[-1] < 0
            doubled_rises = all(a < b for a, b in zip(doubled[-4:], doubled[-3:])) and doubled[-1] > 0
            good = single_falls and doubled_rises
            witness_ok &= good
            witnesses.append(
                {
                    "D": D,
                    "g": g,
                    "m_range": [4, 12],
                    "single_run_exact_delta": single,
                    "single_run_delta_hat": [row["delta_hat"] for row in single_rows],
                    "doubled_run_exact_delta": doubled,
                    "doubled_run_delta_hat": [row["delta_hat"] for row in doubled_rows],
                    "ok": good,
                }
            )
    check("exact_single_run_supercritical_doubled_run_subcritical_witnesses", witness_ok, witnesses)

    # Mutation control: replace the load-bearing multiplicity 2 by 1 and
    # rebuild the schedule proxy.  The named sub-criticality predicate must
    # fail rather than merely changing an expected label.
    mutant = [row["delta_exact"] for row in first_anchor_deficits(1, 1, 1, 14)[4:]]
    mutation_rejected = all(a > b for a, b in zip(mutant[-5:], mutant[-4:])) and mutant[-1] < 0
    check(
        "mutation_pair_to_single_rebuilds_word_and_breaks_subcriticality",
        mutation_rejected,
        {
            "mutation": "k=2 -> k=1 in the rebuilt geometric word",
            "failing_predicate": "the exact deficit tends to +infinity on the first anchors",
            "late_exact_delta": mutant,
        },
    )

    failures = [row for row in CHECKS if not row["passed"]]
    report = {
        "claim": "L698_pair_multiplicity_threshold",
        "scope": (
            "Exact finite table k=1..64 and exact carry-aware first-anchor deficit witnesses on the "
            "displayed (D,g,m) grid; quantified asymptotics are proved in ../_proof.md."
        ),
        "arithmetic": "Python arbitrary-precision integers; no floating point",
        "checks": CHECKS,
        "summary": {"total": len(CHECKS), "failures": len(failures)},
    }
    destination = Path(args.report)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {destination}: {len(CHECKS)} checks, {len(failures)} failures")
    for row in failures:
        print(f"FAIL: {row['name']}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
