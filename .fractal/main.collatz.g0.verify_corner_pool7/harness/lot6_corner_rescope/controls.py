#!/usr/bin/env python3
"""Planted controls for every lot-6 audit leg and grading dimension."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from audit import AREA, L573, L574, L575, L618, MIXED, PER_SITE, POOL4


FILES = (
    POOL4,
    L575 / "_index.md",
    L575 / "evidence/main.py",
    L575 / "evidence/_index.md",
    L573 / "_index.md",
    L574 / "_index.md",
    L574 / "_proof.md",
    L574 / "evidence/util/theorem_g.py",
    L574 / "evidence/verify/report.md",
    L618 / "_proof.md",
    PER_SITE,
    MIXED,
)


def copy_fixture(root: Path, target: Path) -> None:
    for rel in FILES:
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / rel, dst)


def replace_once(path: Path, old: str, new: str) -> None:
    source = path.read_text(encoding="utf-8")
    if source.count(old) != 1:
        raise RuntimeError(f"control anchor count {source.count(old)} for {old!r}")
    path.write_text(source.replace(old, new), encoding="utf-8")


def run_audit(
    audit: Path,
    root: Path,
    ledger: Path,
    scratch: Path,
    dynamic: bool,
) -> subprocess.CompletedProcess[str]:
    command = [
        sys.executable,
        "-B",
        str(audit),
        "--root",
        str(root),
        "--ledger",
        str(ledger),
        "--scratch",
        str(scratch),
    ]
    if not dynamic:
        command.append("--skip-dynamic")
    return subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=900,
        check=False,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()

    audit = Path(__file__).resolve().parent / "audit.py"
    if args.scratch.exists():
        raise SystemExit(f"scratch already exists: {args.scratch}")
    args.scratch.mkdir(parents=True)

    cases: list[tuple[str, Path, str, str, bool]] = [
        (
            "license_anchor",
            POOL4,
            "Adding \\(J=91\\), or replacing 89 by a",
            "Adding \\(J=92\\), or replacing 89 by a",
            False,
        ),
        (
            "broader_l575_statement",
            L575 / "_index.md",
            "unconditionally s_2 <= 186",
            "unconditionally s_2 <= 185",
            False,
        ),
        (
            "missed_l573_condition",
            L573 / "_index.md",
            "CANDIDATE RELEVANCE (conditional on L575 at tier >= 1; L575",
            "CANDIDATE RELEVANCE (L575",
            False,
        ),
        (
            "remove_l573_refutation_witness",
            L573 / "_index.md",
            "if the commissioner\n  classifies L575's false utility sentence "
            "outside the row being\n  graded, the conditional batch reading "
            "would clear",
            "the parent authored this conditional scope after pool4's "
            "whole-row refutation",
            False,
        ),
        (
            "missed_l574_fence",
            L574 / "_index.md",
            "MINIMAL-EXCESS WORDS (J = 91)",
            "MINIMAL-EXCESS WORDS",
            False,
        ),
        (
            "missed_l618_count",
            L618 / "_proof.md",
            "two preserved independent",
            "three preserved independent",
            False,
        ),
        (
            "missed_mixed_prose",
            MIXED,
            "equals EXACTLY the certified baseline",
            "approximately matches the certified baseline",
            False,
        ),
        (
            "repair_coverage_gate",
            PER_SITE,
            "if ALL_FAILS == EXPECTED_FAILS:\n",
            "if ALL_FAILS == EXPECTED_FAILS and TOTAL == "
            '{"sites": 146008, "T": 64711, "H": 81297, '
            '"size_fail": 5, "wit_fail": 0}:\n',
            True,
        ),
    ]

    for index, (name, rel, old, new, dynamic) in enumerate(cases):
        fixture = args.scratch / f"{index:02d}_{name}" / "root"
        copy_fixture(args.root, fixture)
        replace_once(fixture / rel, old, new)
        result = run_audit(
            audit,
            fixture,
            args.ledger,
            args.scratch / f"{index:02d}_{name}" / "run",
            dynamic,
        )
        out = args.scratch / f"{index:02d}_{name}" / "audit.out"
        out.write_text(result.stdout, encoding="utf-8")
        if result.returncode == 0:
            print(f"CONTROL FAILED TO FLIP: {name}")
            return 1
        first = result.stdout.splitlines()[0] if result.stdout else "<empty>"
        print(f"CONTROL FLIPPED {name}: exit={result.returncode}; {first}")

    print(f"LOT6 CONTROLS: {len(cases)}/{len(cases)} FLIPPED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
