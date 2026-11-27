"""Author checks of denominator controls, prefix graphs and source-dependent seams.

Run: uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_seams/evidence/main.py
Both default and --quick run all five exact checks. Expected runtime: under
three minutes. Inputs are two saved words and one affine descent certificate.
Uses standard-library exact arithmetic and the adjacent quotient-image graph.
Finite tests do not establish ordinary coverage or independent verification.
"""
import subprocess
import sys
from pathlib import Path
from tools import Checker, evidence_parser


def main():
    evidence_parser("Check class controls and conditional seam/folding repairs.").parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    checks = Checker()
    legs = [
        ("class_checks.py", []),
        ("class_checks.py", ["--classes"]),
        ("prefix_context.py", []),
        ("prefix_context.py", ["--full-closure"]),
        ("seam_folding.py", []),
    ]
    with (output / "checks.txt").open("w") as stream:
        for name, args in legs:
            result = subprocess.run([sys.executable, "-O", str(root / "util" / name), *args],
                                    stdout=stream, stderr=subprocess.STDOUT, check=False)
            checks.check(name + " " + " ".join(args), result.returncode == 0)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
