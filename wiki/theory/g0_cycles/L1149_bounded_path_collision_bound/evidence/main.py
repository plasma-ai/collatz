"""Re-execute the complete finite evidence for L1149.

Run from the repository root using uv run --no-sync python and this path.
Coverage, dependencies and limits are stated on the owning claim. The helper
is the retained phase-sensitive cycle driver; no private path is consumed.
--quick only changes the window section, omitting its large correlation check.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    target = wiki / 'research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py'
    flags = ['-' + 'O' * sys.flags.optimize] if sys.flags.optimize else []
    command = [sys.executable, *flags, str(target), '--section', 'bounded_collision']
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)
    checker = Checker()
    checker.check('L1149 evidence re-executed', result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
