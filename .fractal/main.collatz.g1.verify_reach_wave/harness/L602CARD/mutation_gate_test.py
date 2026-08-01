#!/usr/bin/env python3
"""Mutation audit for every L602 evidence entry point.

Each case copies the frozen evidence tree, changes exactly one computed result,
runs the affected entry point, and records stdout/stderr plus the return code.
One additional case targets the cited census count.  That mutation is expected
to expose the frozen driver's banned decoration: the count changes and
``census_match`` becomes false, yet both the driver and the aggregator remain
green.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Case:
    name: str
    target: str
    old: str
    new: str
    command: tuple[str, ...]
    expected_rc_zero: bool
    required_text: tuple[str, ...] = ()


def mutate_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{path}: expected one mutation site, found {count}")
    path.write_text(text.replace(old, new, 1))


def portable(text: str) -> str:
    """Remove the machine-local worktree prefix from captured diagnostics."""
    root = str(Path.cwd().resolve()) + "/"
    return text.replace(root, "<WORKTREE>/")


def run_case(case: Case, source: Path, scratch: Path, out: Path) -> bool:
    case_root = scratch / case.name
    if case_root.exists():
        shutil.rmtree(case_root)
    shutil.copytree(source, case_root)
    mutate_once(case_root / case.target, case.old, case.new)
    output_file = case_root / "case_output.txt"
    cmd = [sys.executable, str(case_root / case.command[0])]
    for arg in case.command[1:]:
        cmd.append(str(output_file) if arg == "{output}" else arg)
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=False)
    generated = output_file.read_text() if output_file.exists() else ""
    transcript = portable(
        f"case={case.name}\n"
        f"target={case.target}\n"
        f"command={' '.join(cmd)}\n"
        f"returncode={proc.returncode}\n"
        "--- process stdout+stderr ---\n"
        f"{proc.stdout}"
        "--- generated output file ---\n"
        f"{generated}"
    )
    (out / f"mutation_{case.name}.txt").write_text(transcript)
    combined = proc.stdout + generated
    outcome_ok = (proc.returncode == 0) == case.expected_rc_zero
    text_ok = all(needle in combined for needle in case.required_text)
    print(
        f"{case.name}: rc={proc.returncode}; "
        f"expected={'GREEN' if case.expected_rc_zero else 'RED'}; "
        f"outcome_ok={outcome_ok}; text_ok={text_ok}"
    )
    return outcome_ok and text_ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path,
                    help="frozen L602 evidence directory")
    ap.add_argument("--scratch", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ns = ap.parse_args()
    ns.scratch.mkdir(parents=True, exist_ok=True)
    ns.out.mkdir(parents=True, exist_ok=True)

    cases = [
        Case(
            "main_computed_closing",
            "main.py",
            'last = dest.read_text().rstrip("\\n").splitlines()[-1]',
            'last = dest.read_text().rstrip("\\n").splitlines()[-1] + " [MUTATED]"',
            ("main.py",),
            False,
            ("FAIL: reach_cell.py closing line",),
        ),
        Case(
            "reach_cell_clearance",
            "reach_cell.py",
            "return max([0] + [sig * n + tau for sig, tau in clearance_terms(cl, s)])",
            "return max([0] + [sig * n + tau for sig, tau in clearance_terms(cl, s)]) + 1",
            ("reach_cell.py", "--trials", "400", "--blocks", "400",
             "--output", "{output}"),
            False,
            ("AssertionError",),
        ),
        Case(
            "threshold_certificate",
            "threshold_chart.py",
            '("log2/log3 > 5/8", 2**8 > 3**5),',
            '("log2/log3 > 5/8", 2**8 < 3**5),',
            ("threshold_chart.py", "--output", "{output}"),
            False,
            ("AssertionError",),
        ),
        Case(
            "resolve_clearance",
            "resolve_reach_verify.py",
            "return max(0, max(vals))",
            "return max(0, max(vals)) + 1",
            ("resolve_reach_verify.py", "--output", "{output}"),
            False,
            ("CHECK(S) FAILED",),
        ),
        # The driver's docstring says every check uses exact integer/rational
        # arithmetic.  Its theta containment check actually converts the
        # bracket to float and adds a 2e-6 tolerance.  This mutated decimal is
        # strictly below the printed certified lower endpoint, yet is accepted.
        Case(
            "resolve_float_bracket_decoration",
            "resolve_reach_verify.py",
            "1: -0.020439303661, 2: 0.237501325598",
            "1: -0.020440500000, 2: 0.237501325598",
            ("resolve_reach_verify.py", "--output", "{output}"),
            True,
            ("printed -0.020440500000 contained=True",
             "CHECKS=all stated checks passed"),
        ),
        Case(
            "audit_k4_score",
            "audit_k4_reach.py",
            'kap = sd["kappa"][s] + (1 if mutate else 0)',
            'kap = sd["kappa"][s] + 1 + (1 if mutate else 0)',
            ("audit_k4_reach.py", "--output", "{output}"),
            False,
            ("K4 AUDIT RESULT: RED",),
        ),
        # Banned-move exhibit: the exact census is prominently cited, but the
        # boolean which compares it with that citation is never added to the
        # driver's failure count.
        Case(
            "resolve_census_decoration",
            "resolve_reach_verify.py",
            "n_div += cdiv",
            "n_div += cdiv + 1",
            ("resolve_reach_verify.py", "--output", "{output}"),
            True,
            ("match_converge=False", "CHECKS=all stated checks passed"),
        ),
    ]

    results = [run_case(case, ns.source, ns.scratch, ns.out) for case in cases]

    # Show that main.py also accepts the mutated count.  The child driver's
    # closing line remains its expected green string, so the aggregator cannot
    # detect the false census even though its own docstring says it asserts the
    # cited census implementation.
    agg_root = ns.scratch / "main_accepts_decorated_census"
    if agg_root.exists():
        shutil.rmtree(agg_root)
    shutil.copytree(ns.source, agg_root)
    mutate_once(agg_root / "resolve_reach_verify.py", "n_div += cdiv",
                "n_div += cdiv + 1")
    proc = subprocess.run([sys.executable, str(agg_root / "main.py")], text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          check=False)
    resolve_output = (agg_root / "output" / "resolve_reach_verify.txt").read_text()
    agg_text = portable(
        "case=main_accepts_decorated_census\n"
        f"returncode={proc.returncode}\n"
        "--- aggregator stdout+stderr ---\n"
        f"{proc.stdout}"
        "--- mutated resolve output ---\n"
        f"{resolve_output}"
    )
    (ns.out / "mutation_main_accepts_decorated_census.txt").write_text(agg_text)
    agg_ok = (
        proc.returncode == 0
        and "all four drivers green" in proc.stdout
        and "match_converge=False" in resolve_output
        and "CHECKS=all stated checks passed" in resolve_output
    )
    print(
        "main_accepts_decorated_census: "
        f"rc={proc.returncode}; expected=GREEN-BUT-INVALID; exhibit_ok={agg_ok}"
    )
    results.append(agg_ok)

    all_ok = all(results)
    print(f"MUTATION_AUDIT_EXPECTATIONS_MET={all_ok}")
    print("BANNED_MOVE_REPRODUCED=" + str(agg_ok))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
