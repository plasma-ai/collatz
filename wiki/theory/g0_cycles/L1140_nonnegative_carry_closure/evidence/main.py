"""Re-execute L1140's finite carry checks and sign/multiplier controls.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical coverage. This is finite author evidence,
not a proof of the unbounded lemma or an independent review.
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
        [sys.executable, str(target), '--section', 'carries'], check=False
    )
    checks.check('complete finite carry evidence re-executed', result.returncode == 0)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
