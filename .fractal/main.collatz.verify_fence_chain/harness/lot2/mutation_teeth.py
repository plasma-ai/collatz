#!/usr/bin/env python3
"""Mutation audit for all five frozen lot-2 evidence drivers.

Each mutation is made in a private copy.  Success means every falsified
load-bearing assertion produces a nonzero process status and a printed FAIL.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys


MUTATIONS = {
    "main.py": (
        "if 3 ** O + C + 2 ** N > 2 * 3 ** N:",
        "if 3 ** O + C + 2 ** N > 1 * 3 ** N:",
        "Lemma 1 ceiling constant 2 replaced by 1",
    ),
    "vacuity_probe.py": (
        "FIVE_THIRDS = Fraction(5, 3)",
        "FIVE_THIRDS = Fraction(3, 2)",
        "H1 ceiling 5/3 replaced by 3/2",
    ),
    "slope_floor_probe.py": (
        "and 1.899 < last <= 1.9,",
        "and 1.899 < last <= 1.89,",
        "19/10 extremal target tightened below the printed exact ratio",
    ),
    "fhi_dictionary.py": (
        "if not (best_all / 2 <= Hstar[N]):",
        "if not (best_all <= Hstar[N]):",
        "running-max dictionary lower coefficient 1/2 replaced by 1",
    ),
    "fhi_main.py": (
        "if not (Hstar + 1 <= 2 * Fraction(3, 2) ** O[N]):",
        "if not (Hstar + 1 <= 1 * Fraction(3, 2) ** O[N]):",
        "ones-count ceiling constant 2 replaced by 1",
    ),
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, help="repository root")
    parser.add_argument(
        "--frozen-evidence",
        required=True,
        help="path to the git-archive-extracted frozen evidence directory",
    )
    parser.add_argument(
        "--work",
        required=True,
        help="private mutation-copy directory",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    evidence = (root / args.frozen_evidence).resolve()
    work = (root / args.work).resolve()
    if not evidence.is_dir():
        raise SystemExit(f"missing evidence directory: {evidence}")
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)

    failures = 0
    for filename, (old, new, description) in MUTATIONS.items():
        source = evidence / filename
        target = work / filename
        text = source.read_text()
        occurrences = text.count(old)
        if occurrences != 1:
            print(
                f"FAIL {filename}: mutation source occurrence count={occurrences}, expected 1"
            )
            failures += 1
            continue
        target.write_text(text.replace(old, new, 1))
        run = subprocess.run(
            [sys.executable, str(target)],
            cwd=work,
            text=True,
            capture_output=True,
            timeout=180,
            check=False,
        )
        output = run.stdout + run.stderr
        printed_fail = any(line.startswith("FAIL") for line in output.splitlines())
        fired = run.returncode != 0 and printed_fail
        first_fail = next(
            (line for line in output.splitlines() if line.startswith("FAIL")),
            "NO PRINTED FAIL",
        )
        print(
            f"{'PASS' if fired else 'FAIL'} MUTATION {filename}: {description}; "
            f"returncode={run.returncode}; first_failure={first_fail}"
        )
        print(
            "  failing input: the named one-token/one-constant mutation must make "
            "the copied driver print FAIL and return nonzero"
        )
        if not fired:
            failures += 1

    print(f"mutation_drivers={len(MUTATIONS)} failures={failures}")
    if failures:
        print("MUTATION_TEETH=failed")
        return 1
    print("MUTATION_TEETH=all-fired")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
