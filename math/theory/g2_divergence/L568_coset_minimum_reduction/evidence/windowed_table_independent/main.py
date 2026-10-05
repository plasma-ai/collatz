#!/usr/bin/env python3
# evidence: manual
"""Aggregate the two independent Subject 5 legs and all firing controls."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path


def run(command: list[str]) -> None:
    print("$ " + " ".join(command))
    completed = subprocess.run(command, text=True, capture_output=True)
    if completed.stdout:
        print(completed.stdout, end="")
    if completed.stderr:
        print(completed.stderr, end="", file=sys.stderr)
    if completed.returncode:
        raise SystemExit(
            f"subcommand failed with status {completed.returncode}: {command}"
        )


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", type=Path, required=True)
    parser.add_argument("--window-offset", type=int, required=True)
    parser.add_argument("--window-length", type=int, required=True)
    parser.add_argument("--anchor-three-exponent", type=int, required=True)
    parser.add_argument("--expected", type=Path, required=True)
    parser.add_argument("--expected-b1", type=Path, required=True)
    parser.add_argument("--expected-alternative", type=Path, required=True)
    parser.add_argument("--expected-convention", type=Path, required=True)
    parser.add_argument("--expected-mutations", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if args.window_length <= 0:
        raise SystemExit("--window-length must be positive")

    here = Path(__file__).resolve().parent
    args.output_dir.mkdir(parents=True, exist_ok=True)
    leg_a = args.output_dir / "leg_a.csv"
    leg_b = args.output_dir / "leg_b.csv"
    convention = args.output_dir / "convention_ledger.json"
    alternative = args.output_dir / "alternative_halving.csv"
    indexed_b1 = args.output_dir / "indexed_b1.csv"
    mutations = args.output_dir / "mutation_results.json"
    shared = [
        "--window-offset",
        str(args.window_offset),
        "--window-length",
        str(args.window_length),
        "--anchor-three-exponent",
        str(args.anchor_three_exponent),
    ]
    run(
        [
            sys.executable,
            str(here / "convention_audit.py"),
            "--artifact",
            str(args.artifact),
            "--output",
            str(convention),
        ]
    )
    run(
        [
            sys.executable,
            str(here / "leg_a_doubling_scan.py"),
            *shared,
            "--output",
            str(leg_a),
        ]
    )
    run(
        [
            sys.executable,
            str(here / "leg_b_reverse_halving.py"),
            *shared,
            "--output",
            str(leg_b),
        ]
    )
    if leg_a.read_bytes() != leg_b.read_bytes():
        raise SystemExit(
            f"independent table mismatch: leg_a={digest(leg_a)} leg_b={digest(leg_b)}"
        )
    if leg_a.read_bytes() != args.expected.read_bytes():
        raise SystemExit(
            f"committed table mismatch: generated={digest(leg_a)} "
            f"expected={digest(args.expected)}"
        )
    run(
        [
            sys.executable,
            str(here / "leg_a_doubling_scan.py"),
            "--window-offset",
            str(args.window_offset),
            "--window-length",
            str(args.window_length),
            "--anchor-three-exponent",
            "1",
            "--output",
            str(indexed_b1),
        ]
    )
    run(
        [
            sys.executable,
            str(here / "alternative_halving_scan.py"),
            "--window-offset",
            str(args.window_offset),
            "--window-length",
            str(args.window_length),
            "--output",
            str(alternative),
        ]
    )
    if indexed_b1.read_bytes() != args.expected_b1.read_bytes():
        raise SystemExit(
            f"committed b=1 table mismatch: generated={digest(indexed_b1)} "
            f"expected={digest(args.expected_b1)}"
        )
    if alternative.read_bytes() != args.expected_alternative.read_bytes():
        raise SystemExit(
            f"committed halving alternative mismatch: generated={digest(alternative)} "
            f"expected={digest(args.expected_alternative)}"
        )
    run(
        [
            sys.executable,
            str(here / "mutation_controls.py"),
            "--table",
            str(leg_a),
            "--output",
            str(mutations),
        ]
    )
    for generated, expected, label in (
        (convention, args.expected_convention, "convention ledger"),
        (mutations, args.expected_mutations, "mutation ledger"),
    ):
        if generated.read_bytes() != expected.read_bytes():
            raise SystemExit(
                f"committed {label} mismatch: generated={digest(generated)} "
                f"expected={digest(expected)}"
            )
    print(
        "SUBJECT5_AGGREGATE PASS "
        f"table_sha256={digest(leg_a)} "
        f"b1_sha256={digest(indexed_b1)} "
        f"convention_sha256={digest(convention)} "
        f"alternative_sha256={digest(alternative)} "
        f"mutations_sha256={digest(mutations)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
