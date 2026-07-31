#!/usr/bin/env python3
"""False-content mutation and canonical-aggregation screen for four engines."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from exact_common import (
    DOOR_REL,
    EVIDENCE_REL,
    certified_digits,
    convergents,
)


CASES = [
    (
        "hr_range_109",
        "hr_geometric_gap.py",
        "for j in range(8, 118):",
        "for j in range(8, 117):",
    ),
    (
        "hr_closed_constant_80",
        "hr_geometric_gap.py",
        "- 8.813",
        "- 80.0",
    ),
    (
        "hr_cap_100",
        "hr_geometric_gap.py",
        "hard_cap=40000",
        "hard_cap=100",
    ),
    (
        "hr_drop_sharp_h20",
        "hr_geometric_gap.py",
        "(20, 50, 100, 200, 400)",
        "(50, 100, 200, 400)",
    ),
    (
        "norm_bound_len_13",
        "norm_bound_check.py",
        'default=14)',
        'default=13)',
    ),
    (
        "norm_sigma_5295",
        "norm_bound_check.py",
        "mixed_lt(5296, 10000)",
        "mixed_lt(5295, 10000)",
    ),
    (
        "norm_drop_half_boundary",
        "norm_bound_check.py",
        "<= t and survives(w)",
        "< t and survives(w)",
    ),
    (
        "cp_range_109",
        "cp_witness_periods.py",
        "range(8, 118)",
        "range(8, 117)",
    ),
    (
        "cp_hardcoded_11_levels",
        "cp_witness_periods.py",
        "At 10 levels every",
        "At 11 levels every",
    ),
    (
        "cp_h_count_199",
        "cp_witness_periods.py",
        "range(1, 201)",
        "range(1, 200)",
    ),
    (
        "cond_range_109",
        "cond3_scope.py",
        "range(8, 118)",
        "range(8, 117)",
    ),
    (
        "cond_false_log2_lower",
        "cond3_scope.py",
        "Fraction(158, 100)",
        "Fraction(159, 100)",
    ),
    (
        "cond_false_log2_49_bound",
        "cond3_scope.py",
        "need = lambda L: 24 +",
        "need = lambda L: 20 +",
    ),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--scratch", required=True, type=Path)
    ap.add_argument("--summary", required=True, type=Path)
    ap.add_argument("--control-missing-case", action="store_true")
    args = ap.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=False)
    source_dir = args.root / EVIDENCE_REL

    cases = CASES[:-1] if args.control_missing_case else CASES
    accepted: list[str] = []
    rejected: list[str] = []
    for index, (name, filename, old, new) in enumerate(cases):
        case_dir = args.scratch / f"{index:02d}_{name}"
        case_dir.mkdir()
        target = case_dir / filename
        shutil.copy2(source_dir / filename, target)
        text = target.read_text()
        if text.count(old) < 1:
            raise AssertionError(f"mutation anchor absent for {name}: {old!r}")
        target.write_text(text.replace(old, new, 1))
        out = case_dir / "out.json"
        result = subprocess.run(
            [sys.executable, str(target), str(out)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=1200,
        )
        (case_dir / "run.out").write_text(result.stdout)
        classification = "ACCEPTED" if result.returncode == 0 else "REJECTED"
        (accepted if result.returncode == 0 else rejected).append(name)
        last = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "<empty>"
        print(
            f"MUTATION {classification} name={name} rc={result.returncode} "
            f"last={last}"
        )
        if name == "hr_cap_100":
            if result.returncode != 0 or "(13, 100, 114)" not in result.stdout:
                raise AssertionError("cap-exhaustion witness did not reproduce")

    expected = {row[0] for row in CASES}
    if args.control_missing_case:
        raise AssertionError("planted screen inventory is missing one case")
    if set(accepted) != expected or rejected:
        raise AssertionError(
            f"mutation classifications moved: accepted={accepted} rejected={rejected}"
        )

    # Independently confirm that the capped value printed as an exact reach is
    # still live under the literal W inequality, not merely under the
    # author's bit-length proxy.
    digits, _ = certified_digits()
    r, m = 13, 100
    tail = digits[: r + 2] + [2] * (m + 2)
    p, q = convergents(tail)
    n = p[r + 1] - 3 * p[r] - 21
    j = r + m
    cap_lhs = (1 << n) * q[r + 1] ** 4
    cap_rhs = (q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2)) ** 4
    if not cap_lhs > cap_rhs:
        raise AssertionError("r=13,m=100 is not actually live under W")

    canonical = (source_dir / "main.py").read_text()
    omitted = [
        engine
        for engine in (
            "hr_geometric_gap.py",
            "norm_bound_check.py",
            "cp_witness_periods.py",
            "cond3_scope.py",
        )
        if engine not in canonical
    ]
    if len(omitted) != 4:
        raise AssertionError(f"canonical aggregation inventory moved: {omitted}")

    payload_consumers: dict[str, list[str]] = {}
    all_python = list((args.root / DOOR_REL / "evidence").rglob("*.py"))
    for payload in (
        "hr_geometric_gap_output.json",
        "norm_bound_output.json",
        "cp_witness_output.json",
        "cond3_scope_output.json",
    ):
        payload_consumers[payload] = [
            str(path.relative_to(args.root))
            for path in all_python
            if path.name
            not in {
                "hr_geometric_gap.py",
                "norm_bound_check.py",
                "cp_witness_periods.py",
                "cond3_scope.py",
            }
            and payload in path.read_text(errors="ignore")
        ]
    if any(payload_consumers.values()):
        raise AssertionError(f"unexpected author payload readback: {payload_consumers}")

    summary = {
        "accepted": accepted,
        "rejected": rejected,
        "canonical_main_omits": omitted,
        "payload_consumers": payload_consumers,
    }
    args.summary.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(
        f"FINDING engine_false_content accepted={len(accepted)} rejected=0 "
        f"names={accepted}"
    )
    print(
        "FINDING cap_exhaustion "
        "exact_reach_all_twos(hard_cap=100) returns the live cap for r=13, "
        "prints it as exact reach (13,100,114), and exits 0; independent "
        "integer evaluation confirms W(13,113)"
    )
    print(
        "FINDING aggregation/readback "
        f"canonical depth_free/main.py omits={omitted}; all four generated "
        "payloads have zero author-side Python consumers"
    )


if __name__ == "__main__":
    main()
