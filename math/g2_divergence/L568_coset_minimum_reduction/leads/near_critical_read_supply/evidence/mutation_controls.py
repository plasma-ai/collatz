#!/usr/bin/env python3
"""Measured planted mutations for every 137.2 attack driver.

Each control runs an unmutated baseline (which must exit 0), then a planted
mutation (which must exit nonzero), reads back both JSON artifacts, and counts
the cells or exact integer mass moved.  A printed failure is irrelevant unless
the subprocess exit changes; this harness checks both content and exits.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Callable

from keyhole_common import Verdict


HERE = Path(__file__).resolve().parent


def run_driver(
    driver: str, out: Path, log: Path, mutation: str = "none"
) -> tuple[int, dict[str, object]]:
    out.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, str(HERE / driver), "--out", str(out)]
    if mutation != "none":
        command += ["--mutation", mutation]
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    log.write_text(
        "COMMAND: " + " ".join(command) + "\n"
        + f"EXIT: {proc.returncode}\n"
        + "--- STDOUT ---\n"
        + proc.stdout
        + "--- STDERR ---\n"
        + proc.stderr
    )
    json_files = sorted(out.glob("*.json"))
    if len(json_files) != 1:
        raise AssertionError(f"expected one JSON artifact under {out}, got {json_files}")
    return proc.returncode, json.loads(json_files[0].read_text())


def rung_set(payload: dict[str, object]) -> set[tuple[int, int]]:
    return {
        (int(row["A"]), int(row["K"]))
        for row in payload["rows"]  # type: ignore[index]
    }


def state_l1(a: dict[str, object], b: dict[str, object]) -> int:
    total = 0
    for ra, rb in zip(a["rungs"], b["rungs"]):  # type: ignore[index]
        ca = ra["represented_state_counts"]
        cb = rb["represented_state_counts"]
        for key in set(ca) | set(cb):
            total += abs(int(ca.get(key, 0)) - int(cb.get(key, 0)))
    return total // 2


def level_mass(payload: dict[str, object]) -> int:
    return sum(
        int(value)
        for rung in payload["rungs"]  # type: ignore[index]
        for value in rung["level_counts"].values()
    )


def visit_count_delta(
    a: dict[str, object], b: dict[str, object], key: str
) -> int:
    return sum(
        abs(int(ra["counts"][key]) - int(rb["counts"][key]))
        for ra, rb in zip(a["rungs"], b["rungs"])  # type: ignore[index]
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("output") / "mutations",
    )
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    verdict = Verdict()
    records: list[dict[str, object]] = []

    cases: list[
        tuple[
            str,
            str,
            str,
            Callable[[dict[str, object], dict[str, object]], int],
        ]
    ] = [
        (
            "near_threshold64",
            "near_critical_rungs.py",
            "threshold64",
            lambda base, mut: len(rung_set(base) ^ rung_set(mut)),
        ),
        (
            "endpoint_drop_parity",
            "lowest_endpoint_census.py",
            "drop_parity",
            lambda base, mut: int(mut["formula_sweep"]["moved"]),  # type: ignore[index]
        ),
        (
            "endpoint_threshold_half",
            "lowest_endpoint_census.py",
            "threshold_half",
            lambda base, mut: abs(level_mass(base) - level_mass(mut)),
        ),
        (
            "visit_quantifier_collapse",
            "mandatory_visit_census.py",
            "collapse_quantifier",
            lambda base, mut: visit_count_delta(base, mut, "all_visit_zero"),
        ),
        (
            "visit_threshold_half",
            "mandatory_visit_census.py",
            "threshold_half",
            lambda base, mut: visit_count_delta(base, mut, "designated_read")
            + visit_count_delta(base, mut, "reading_visits"),
        ),
    ]

    for name, driver, mutation, measure in cases:
        case_dir = args.out / name
        baseline_rc, baseline = run_driver(
            driver,
            case_dir / "baseline",
            case_dir / "baseline.log",
        )
        mutant_rc, mutant = run_driver(
            driver,
            case_dir / "mutant",
            case_dir / "mutant.log",
            mutation,
        )
        moved = measure(baseline, mutant)
        verdict.check(
            f"{name}: baseline passes, mutation dies, content moves",
            baseline_rc == 0 and mutant_rc != 0 and moved > 0,
            {
                "baseline_exit": baseline_rc,
                "mutant_exit": mutant_rc,
                "moved": str(moved),
            },
        )
        records.append(
            {
                "name": name,
                "driver": driver,
                "mutation": mutation,
                "baseline_exit": baseline_rc,
                "mutant_exit": mutant_rc,
                "moved": str(moved),
                "baseline_log": str((case_dir / "baseline.log").relative_to(args.out)),
                "mutant_log": str((case_dir / "mutant.log").relative_to(args.out)),
            }
        )

    payload = {
        "controls": records,
        "check_count": verdict.checks,
        "failures": verdict.failures,
    }
    (args.out / "mutation_controls.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )
    return verdict.exit_code()


if __name__ == "__main__":
    raise SystemExit(main())

