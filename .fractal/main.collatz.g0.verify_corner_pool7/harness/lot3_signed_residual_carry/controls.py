#!/usr/bin/env python3
"""Planted negative controls for every surviving independent lot-3 leg."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def expect_failure(name: str, command: list[str]) -> None:
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
        check=False,
    )
    if result.returncode == 0:
        raise AssertionError(f"CONTROL MISSED {name}\n{result.stdout}")
    last = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "(empty)"
    print(f"CONTROL FIRED {name} rc={result.returncode} last={last}")


def main() -> None:
    here = Path(__file__).resolve().parent
    py = sys.executable
    node = here.parent.parent
    root = node / "tmp/frozen"
    control_scratch = node / "tmp/lot3_controls"
    control_scratch.mkdir(parents=True, exist_ok=True)
    pristine_output = control_scratch / "pristine_author.out"
    pristine_outdir = control_scratch / "pristine_author_data"
    pristine_outdir.mkdir(exist_ok=True)
    engine = (
        root
        / "math/spine_potential/L526_no_nontrivial_t_cycles/doors/"
        "corner_window/evidence/signed_residual_carry/independent_recheck.py"
    )
    pristine = subprocess.run(
        [py, str(engine), str(pristine_outdir)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
        check=False,
    )
    pristine_output.write_text(pristine.stdout)
    if pristine.returncode or "INDEPENDENT RECHECK PASS: 0 failures" not in pristine.stdout:
        raise AssertionError("could not construct pristine author-output control input")
    controls = (
        (
            "exact lift constant mutation",
            [py, str(here / "exact_lift.py"), "--mutate-lift"],
        ),
        (
            "corrupt one orbit-prefix state",
            [py, str(here / "exact_lift.py"), "--mutate-state"],
        ),
        (
            "even-branch condition mutation",
            [py, str(here / "two_branch_dynamics.py"), "--mutate-even-branch"],
        ),
        (
            "grammar branch coefficient mutation",
            [py, str(here / "grammar_injectivity.py"), "--mutate-branch"],
        ),
        (
            "binomial cardinality mutation",
            [py, str(here / "grammar_injectivity.py"), "--mutate-count"],
        ),
        (
            "block-event power mutation",
            [py, str(here / "block_event_corner_anchor.py"), "--mutate-block-map"],
        ),
        (
            "corner Decimal floor threshold mutation",
            [
                py,
                str(here / "block_event_corner_anchor.py"),
                "--mutate-decimal-floor",
            ],
        ),
        (
            "corner upper-anchor threshold mutation",
            [
                py,
                str(here / "block_event_corner_anchor.py"),
                "--mutate-corner-threshold",
            ],
        ),
        (
            "internal floor formula mutation",
            [py, str(here / "supplied_facts.py"), "--mutate-floor"],
        ),
        (
            "t0 mod-4 conjunct mutation",
            [py, str(here / "supplied_facts.py"), "--mutate-mod4"],
        ),
        (
            "twin state inventory corruption",
            [
                py,
                str(here / "twin_scope.py"),
                "--root",
                str(root),
                "--mutate-twin-state",
            ],
        ),
        (
            "sign-site spend overreach mutation",
            [
                py,
                str(here / "twin_scope.py"),
                "--root",
                str(root),
                "--mutate-scope",
            ],
        ),
        (
            "quoted author check-count mutation",
            [
                py,
                str(here / "restatement_fidelity.py"),
                "--root",
                str(root),
                "--author-output",
                str(pristine_output),
                "--mutate-expected-count",
            ],
        ),
        (
            "dependency standing mutation",
            [py, str(here / "dependency_inventory.py"), "--mutate-status"],
        ),
    )
    for name, command in controls:
        expect_failure(name, command)
    print(f"CONTROL SUMMARY {len(controls)}/{len(controls)} verifier controls fired")


if __name__ == "__main__":
    main()
