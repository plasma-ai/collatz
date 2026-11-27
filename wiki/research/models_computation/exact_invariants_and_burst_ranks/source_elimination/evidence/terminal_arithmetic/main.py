"""Recompute terminal arithmetic and fixed-original calibrations.

Run with uv run --no-sync python followed by this path.
Exact integers and rational intervals; standard library and tools.Checker.
Default: all eight components, sequentially, ordinarily below one minute.
The 48 modular roots, two rational fractions and 36 reduced cases certify
the finite part of L10366 only after its written analytic reduction.
The other panels retain their finite domains; none is universal coverage.
Every failure, including an exhausted trace cap, returns nonzero under -O.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
CASES = [
    ("first_tests", "fixed-original asynchronous identities, 99 power pairs and cycling controls"),
    ("terminal_arithmetic", "rank-28 terminal payment, odd-power entrance and 46 moving-carry guards"),
    ("moving_terminal", "104 native two-valuation guards on complete positive originals"),
    ("rejected_original", "unchanged large original and retained-profile formal scope through256"),
    ("original_terminal", "complete smaller-donor orbit unions and exact unpaid terminal witnesses"),
    ("terminal_decoder", "actual carry31 instance and the specified264 square keys"),
    ("three_odd_reduction", "complete48 root table, certified separation and all36 reduced candidates"),
    ("carry_recursion", "native carry recurrence and four complete cycling controls"),
]

def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--only", choices=[name for name, _ in CASES])
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    flags = ["-O"] if sys.flags.optimize else []
    for name, description in CASES:
        if args.only and name != args.only:
            continue
        log = OUT / (name + ".log")
        with log.open("w") as stream:
            result = subprocess.run(
                [sys.executable, *flags, str(HERE / "util" / (name + ".py"))],
                stdout=stream, stderr=subprocess.STDOUT,
            )
        checker.check(
            description, result.returncode == 0,
            "" if result.returncode == 0 else f"exit {result.returncode}: {log.relative_to(HERE)}",
        )
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
