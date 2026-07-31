#!/usr/bin/env python3
"""Adjudicating driver for the independent lot-2 attack legs."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_leg(
    name: str,
    command: list[str],
    output: Path,
    required: tuple[str, ...],
    timeout: int = 120,
) -> str:
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )
    output.write_text(result.stdout)
    if result.returncode:
        raise AssertionError(f"{name} exited {result.returncode}; see {output}")
    for carrier in required:
        if carrier not in result.stdout:
            raise AssertionError(f"{name} missed carrier {carrier!r}; see {output}")
    print(result.stdout, end="")
    return name


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    args.root = args.root.resolve()
    args.scratch = args.scratch.resolve()
    if args.scratch.exists():
        shutil.rmtree(args.scratch)
    args.scratch.mkdir(parents=True)

    pin = args.root / ".frozen-pin"
    if pin.read_text().strip() != "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d":
        raise AssertionError("wrong or missing frozen pin")
    page = (
        args.root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/block_compression.md"
    ).read_text()
    for carrier in (
        "closure of the family's residual set is",
        "r_{\\max}^{91}|I|=2^{-83.03}",
        "leaves needed at depth \\(n\\) number at",
        "least \\(P(n)=",
        "cannot lower this door's finishing price by either",
    ):
        if carrier not in page:
            raise AssertionError(f"frozen finding carrier missing: {carrier}")

    here = Path(__file__).resolve().parent
    py = sys.executable
    legs = []
    legs.append(
        run_leg(
            "lemma_a",
            [py, str(here / "lemma_a_attack.py"), "--max-m", "5"],
            args.scratch / "lemma_a.out",
            ("PASS lemma_a_cartesian",),
        )
    )
    legs.append(
        run_leg(
            "ifs",
            [py, str(here / "ifs_exact.py")],
            args.scratch / "ifs_exact.out",
            (
                "PASS ifs_exact_cover",
                "FINDING finite_closure",
                "FINDING truncation_bound",
                "PASS corrected_finite_net",
                "FINDING decimal_precision",
            ),
        )
    )
    legs.append(
        run_leg(
            "lemma_c",
            [py, str(here / "certificate_floor.py")],
            args.scratch / "certificate_floor.out",
            ("PASS certificate_floor",),
        )
    )
    legs.append(
        run_leg(
            "membership",
            [py, str(here / "membership_rotations.py"), "--max-knobs", "5"],
            args.scratch / "membership.out",
            ("PASS membership_by_rotations", "DISJOINT membership route"),
        )
    )
    legs.append(
        run_leg(
            "horn",
            [py, str(here / "horn_direction.py"), "--max-n", "20"],
            args.scratch / "horn_direction.out",
            ("PASS prefix_census_integer", "FINDING horn_floor_direction"),
        )
    )
    legs.append(
        run_leg(
            "evidence_gates",
            [
                py,
                str(here / "evidence_gate_mutations.py"),
                "--root",
                str(args.root),
                "--scratch",
                str(args.scratch / "author_mutations"),
            ],
            args.scratch / "evidence_gate_mutations.out",
            (
                "FINDING evidence_gate_mutations",
                "FINDING membership_reproducibility",
            ),
            timeout=180,
        )
    )
    print(
        f"SUMMARY {len(legs)}/{len(legs)} independent attack legs adjudicated: "
        "Lemma A, Lemma C, and membership survived; Lemma D's literal finite "
        "closure/error bound, horn-2's floor inference, and evidence gating fell"
    )


if __name__ == "__main__":
    main()
