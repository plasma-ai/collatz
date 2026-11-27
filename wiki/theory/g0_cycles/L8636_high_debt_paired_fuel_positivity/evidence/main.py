"""Replay the declared finite scope of L8636; no tier promotion."""
import subprocess
import sys
from pathlib import Path
from tools import Checker, evidence_parser

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    driver = wiki / "research/g0_cycles/nonone_returns/fuel_packets/evidence/main.py"
    result = subprocess.run([sys.executable, "-O", str(driver), '--select', 'low_faces', '--select', 'census'], check=False)
    checker = Checker(quiet=True)
    checker.check("L8636 exact replay", result.returncode == 0)
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
