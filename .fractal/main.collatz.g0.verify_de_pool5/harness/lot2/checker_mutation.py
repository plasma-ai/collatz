#!/usr/bin/env python3
"""Show that the frozen selector checker ignores the zero-hit clause."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


REL = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control", choices=("none", "covered_clause"), default="none"
    )
    args = parser.parse_args()
    root = Path(args.frozen_root).resolve()
    page = root / REL / "selector_theorem.md"
    checker_dir = root / REL / "evidence/depth_free"
    checker = checker_dir / "selector_certify.py"
    source = page.read_text()

    if args.control == "none":
        old = "The exact direct tables have zero\nletter-valid hits"
        new = "The exact direct tables have seven\nletter-valid hits"
        label = "opposite zero-hit clause"
    else:
        old = "80 / 1,760 / 85,280 / 187,408"
        new = "81 / 1,760 / 85,280 / 187,408"
        label = "covered census-count clause"
    if source.count(old) != 1:
        raise RuntimeError(f"expected one frozen occurrence of {old!r}")

    with tempfile.TemporaryDirectory(prefix="lot2-checker-mutation-") as td:
        td_path = Path(td)
        mutant = td_path / "selector_theorem.md"
        output = td_path / "output.json"
        mutant.write_text(source.replace(old, new))
        result = subprocess.run(
            [
                sys.executable,
                str(checker),
                "--dossier",
                str(mutant),
                "--output",
                str(output),
            ],
            cwd=checker_dir,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=180,
            check=False,
        )
        print(f"MUTATION: {label}")
        print(f"AUTHOR_CHECKER_RETURN_CODE: {result.returncode}")
        summary = [
            line
            for line in result.stdout.splitlines()
            if "CERTIFICATION" in line or "kill tests:" in line
        ]
        print("AUTHOR_CHECKER_SUMMARY:", summary)
        failures = None
        if output.exists():
            failures = json.loads(output.read_text()).get("failures")
        print("AUTHOR_CHECKER_FAILURES:", failures)

    if args.control == "none":
        finding = result.returncode == 0 and failures == []
        if finding:
            print(
                "CHECKER MUTATION FINDING EXHIBITED: the checker accepts the "
                "mutually incompatible seven-hit clause."
            )
            return 0
        print("NO CHECKER MUTATION FINDING: the opposite clause was rejected.")
        return 1

    detected = result.returncode != 0
    print(
        "COVERED-CLAUSE CONTROL:",
        "DETECTED" if detected else "MISSED",
    )
    # A control is expected to return nonzero to the aggregate runner.
    return 1 if detected else 0


if __name__ == "__main__":
    raise SystemExit(main())
