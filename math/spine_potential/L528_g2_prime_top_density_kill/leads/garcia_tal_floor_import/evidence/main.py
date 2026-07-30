"""Aggregated verify legs for the Garcia--Tal FLOOR import.

Runs the four independently authored verification legs with their pinned
arguments and requires each leg's printed verdict line. The legs are
structurally disjoint from the frozen dossier's own audit script (D1 is the
required disjoint reproduction); each leg documents a failing input in its
directory's negative_control.txt. Exit 0 = every leg green.
"""

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

LEGS = [
    (
        "verify/b1_bound_summation/check.py",
        ["--start-j", "29", "--partial-end", "400"],
        "B1 VERDICT: convergent, with all pre-threshold blocks paid finitely",
    ),
    (
        "verify/b2_chernoff/check.py",
        ["--min-depth", "29", "--max-depth", "200"],
        "B2 VERDICT: all dossier Chernoff and exponent constants certified",
    ),
    (
        "verify/d1_reverse_lift/check.py",
        ["--max-depth", "12", "--max-k", "128", "--max-x", "512"],
        "D1 VERDICT: author parity and translation counts reproduced disjointly",
    ),
    (
        "verify/r5_twin/check.py",
        ["--sign", "-1", "--max-n", "300", "--max-depth", "12",
         "--census-power", "18"],
        "R5 TWIN VERDICT: the arithmetic sparsity theorem is sign-twin safe",
    ),
]


def main() -> int:
    for rel, args, verdict in LEGS:
        script = HERE / rel
        proc = subprocess.run(
            [sys.executable, str(script), *args],
            capture_output=True, text=True,
        )
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        if proc.returncode != 0:
            print(f"FAIL {rel}: exit {proc.returncode}")
            return 1
        if verdict not in proc.stdout:
            print(f"FAIL {rel}: verdict line missing")
            return 1
        print(f"PASS {rel}")
    print("OVERALL PASS -- all four verify legs green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
