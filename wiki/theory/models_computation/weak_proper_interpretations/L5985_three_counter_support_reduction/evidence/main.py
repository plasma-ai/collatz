"""Recompute all support reductions, exact weighted interfaces, rational failures, and integral control paths."""

from pathlib import Path
import subprocess
import sys
import tempfile
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
LEGS = [
    'support_faces.py',
    'face_shapes.py',
    'image_geometry.py',
    'autonomous_checks.py',
    'feedback_checks.py',
    'chain_phases.py',
    'forced_pair_checks.py',
    'fixed_chain_checks.py',
    'residual_geometry.py',
    'model_checks.py',
    'fit_repair_checks.py',
    'integer_controls.py',
]


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        args.outdir.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='exact-', dir=args.outdir) as directory:
            for leg in LEGS:
                command = (
                    [sys.executable]
                    + ([] if __debug__ else ['-O'])
                    + [str(HERE / 'util' / leg), directory]
                )
                result = subprocess.run(
                    command, capture_output=True, text=True, check=False
                )
                if not checker.check(
                    leg,
                    result.returncode == 0,
                    result.stdout + result.stderr if result.returncode else '',
                ):
                    print(result.stdout + result.stderr, file=sys.stderr)
                    break
                print(leg + ': exact checks passed', flush=True)
    except (OSError, ValueError, RuntimeError) as err:
        checker.check('evidence execution', False, str(err))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
