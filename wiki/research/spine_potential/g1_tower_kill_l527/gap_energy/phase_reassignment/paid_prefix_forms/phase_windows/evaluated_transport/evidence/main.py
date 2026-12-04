"""Exact finite evidence for evaluated signed transport and its scoped limits.

Full coverage includes all documented finite domains. --quick runs only the
cubic theorem, source-class bounds, cycle controls and two-shift identities.
All checks remain active under python -O. Generated ledgers are disposable.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())


def main():
    args = evidence_parser(__doc__).parse_args()
    jobs = ['cubic_checks.py', 'shift_checks.py']
    if args.quick:
        print('Reduced coverage: product, lattice and saturation domains omitted.')
    else:
        jobs += ['product_prices.py', 'algebra_controls.py', 'short_pairs.py',
                 'image_factors.py', 'native_windows.py', 'theta_products.py',
                 'saturation_checks.py']
    checker = Checker()
    for name in jobs:
        print('Checking', name, flush=True)
        result = subprocess.run([sys.executable, '-O', str(HERE / 'util' / name)],
                                cwd=ROOT, text=True, capture_output=True)
        checker.check(name, result.returncode == 0,
                      (result.stdout + result.stderr)[-6000:])
        if result.returncode:
            break
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
