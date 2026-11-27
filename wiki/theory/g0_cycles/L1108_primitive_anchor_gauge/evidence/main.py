"""Re-execute the exact shared evidence for L1108.

Run from the repository root using uv run --no-sync python and this path.
Finite samples of the coefficient-level gauge identity and its integer controls; the general statement rests on the algebraic proof.
Default is the full coverage for this claim. The evidence index specifies
what --quick omits, if anything. Mathematical guards survive python -O.
"""

from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    wiki = Path(__file__).resolve().parents[4]
    target = wiki / 'research/g0_cycles/all_anchor_near_spacing/evidence/main.py'
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command.append(str(target))
    if True or args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)
    checks.check('L1108 shared exact evidence re-executed', result.returncode == 0)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
