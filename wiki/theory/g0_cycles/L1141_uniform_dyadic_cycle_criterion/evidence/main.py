"""Re-execute L1141's exact tail comparisons and ten exceptional necklaces.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical coverage. Rhin's source theorem is not
verified by this computation; its qualification remains on the claim card.
"""

from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    wiki = Path(__file__).resolve().parents[4]
    target = wiki / 'research/g0_cycles/integer_root_arithmetic/evidence/main.py'
    result = subprocess.run(
        [sys.executable, str(target), '--section', 'window'], check=False
    )
    checks.check('complete height-window evidence re-executed', result.returncode == 0)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
