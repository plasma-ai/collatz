"""Exact paid source, cut, stair-lattice and phase-window evidence.

Run from the repository root with uv run --no-sync python and this path.
The full deterministic suite includes every domain in the evidence index.
--quick retains the ledger, explicit counterexamples and smallest window,
but omits the finite optimization grids and their larger controls.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())


def main():
    args = evidence_parser(__doc__).parse_args()
    jobs = [('fixture_checks.py', []), ('ledger_checks.py', []),
            ('circuit_checks.py', []), ('failure_checks.py', []), ('witness_checks.py', [])]
    if args.quick:
        jobs.append(('quick_window.py', []))
        print('Reduced coverage: optimization grids, lower-phase scans and larger window controls omitted.')
    else:
        jobs += [('lower_phase.py', []), ('lower_phase_controls.py', []), ('mixed_family.py', [])]
        jobs += [('stair_lattice.py', [mode]) for mode in ('small', 'scaled', 'medium', 'controls')]
        jobs += [('stair_image.py', []), ('stair_phase_pair.py', [])]
        jobs += [('stair_phase_window.py', [mode]) for mode in
                 ('base', 'extension', 'weighted', 'refunded', 'ratios')]
    checker = Checker()
    for name, argv in jobs:
        print('Checking', name, *argv, flush=True)
        result = subprocess.run([sys.executable, '-O', str(HERE / 'util' / name), *argv],
                                cwd=ROOT, text=True, capture_output=True)
        checker.check(name + ' ' + ' '.join(argv), result.returncode == 0,
                      (result.stdout + result.stderr)[-6000:])
        if result.returncode:
            break
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
