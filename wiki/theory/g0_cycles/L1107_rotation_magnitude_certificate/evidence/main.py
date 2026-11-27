"""Re-execute the spacing evidence for L1107.

Run from the repository root using uv run --no-sync python and this path.
Default is full; --quick retains the same mathematical coverage.
See the shared evidence index for runtime and limits.
"""

from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    wiki = Path(__file__).resolve().parents[4]
    target = wiki / 'research/g0_cycles/integer_cycle_divisibility/evidence/main.py'
    result = subprocess.run([sys.executable, *(['-O'] if sys.flags.optimize else []), str(target), '--section', 'spacing'], check=False)
    checks.check('full spacing evidence re-executed', result.returncode == 0)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
