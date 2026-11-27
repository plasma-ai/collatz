"""Replay the stated L8633 scope using the shared exact reset evidence."""

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    driver = wiki / "research/g0_cycles/nonone_returns/seeded_resets/evidence/main.py"
    result = subprocess.run(
        [sys.executable, "-O", str(driver), "--select", "progressions"], check=False
    )
    check = Checker(quiet=True)
    check.check("L8633 exact domain", result.returncode == 0)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
