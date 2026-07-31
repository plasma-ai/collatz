#!/usr/bin/env python3
"""Adjudicating driver for the independent lot-3 attack harness."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


PIN = "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"


def run(
    name: str,
    command: list[str],
    output: Path,
    required: tuple[str, ...],
    timeout: int = 180,
) -> None:
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result.stdout)
    print(result.stdout, end="")
    if result.returncode:
        raise AssertionError(f"{name} exited {result.returncode}; see {output}")
    for carrier in required:
        if carrier not in result.stdout:
            raise AssertionError(f"{name} missed carrier {carrier!r}; see {output}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    scratch = args.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    if (root / ".frozen-pin").read_text().strip() != PIN:
        raise AssertionError("wrong frozen pin")

    here = Path(__file__).resolve().parent
    py = sys.executable
    engine = (
        root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/evidence/signed_residual_carry/independent_recheck.py"
    )
    author_outdir = scratch / "author_output"
    author_outdir.mkdir(exist_ok=True)
    author_stdout = scratch / "author.out"
    run(
        "author_rerun",
        [py, str(engine), str(author_outdir)],
        author_stdout,
        ("INDEPENDENT RECHECK PASS: 0 failures",),
    )

    run(
        "exact_lift",
        [py, str(here / "exact_lift.py")],
        scratch / "exact_lift.out",
        ("PASS exact_lift_third_route", "DISJOINT lift route"),
    )
    run(
        "two_branch",
        [py, str(here / "two_branch_dynamics.py")],
        scratch / "two_branch.out",
        ("PASS two_branch_exact_case_split",),
    )
    run(
        "grammar",
        [py, str(here / "grammar_injectivity.py")],
        scratch / "grammar.out",
        ("PASS grammar_injectivity_by_common_numerator", "DISJOINT grammar route"),
    )
    run(
        "block_corner",
        [py, str(here / "block_event_corner_anchor.py")],
        scratch / "block_corner.out",
        ("PASS block_event_map", "PASS corner_anchor", "PASS delta_bridge"),
    )
    run(
        "supplied_facts",
        [py, str(here / "supplied_facts.py")],
        scratch / "supplied_facts.out",
        ("PASS internal_language_floor", "PASS lattice_completeness"),
    )
    run(
        "twin_scope",
        [py, str(here / "twin_scope.py"), "--root", str(root)],
        scratch / "twin_scope.out",
        ("PASS twin_integer_reconstruction", "PASS sign_scope_honesty"),
    )

    run(
        "restatement",
        [
            py,
            str(here / "restatement_fidelity.py"),
            "--root",
            str(root),
            "--author-output",
            str(author_stdout),
        ],
        scratch / "restatement.out",
        ("PASS restatement_and_rerun_fidelity",),
    )
    run(
        "engine_screening",
        [
            py,
            str(here / "engine_screening.py"),
            "--root",
            str(root),
            "--scratch",
            str(scratch / "screening"),
        ],
        scratch / "engine_screening.out",
        (
            "FINDING author_coverage_gates",
            "FINDING valuation_row_scope",
            "PASS engine_row_inventory",
        ),
        timeout=240,
    )
    run(
        "dependencies",
        [py, str(here / "dependency_inventory.py")],
        scratch / "dependencies.out",
        ("PASS dependency_inventory",),
    )

    print(
        "SUMMARY 6/6 independent mathematical/scope attack legs adjudicated; "
        "3/3 rerun-fidelity, engine-screening, and dependency fence legs "
        "adjudicated"
    )
    print(
        "ADJUDICATION mathematical clauses and sign-site scope survived; "
        "refuted-as-stated on four exact author evidence coverage-gate witnesses "
        "with a secondary v2-proof-comment coverage limitation"
    )


if __name__ == "__main__":
    main()
