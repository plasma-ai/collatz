"""Exact content checks and witnesses for L3895; scope is on the evidence page."""
from pathlib import Path
import sys
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
import content

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    content.run_checks()
    return content.CHECKER.finish()

if __name__ == "__main__":
    raise SystemExit(main())
