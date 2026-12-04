"""Exact source-scope, initial-depth and occupation evidence.

All deterministic domains run by default, also in quick mode. The helper
programs use integer/fraction guards and run with python -O. No cached
output is an input. Finite checks do not establish the asymptotic theorems.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('The small suite retains full coverage in quick mode.')
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for name in ['source_checks', 'occupation_checks', 'epoch_checks']:
        result = subprocess.run([sys.executable, '-O', str(HERE / 'util' / (name + '.py'))],
                                cwd=ROOT, text=True, capture_output=True)
        checker.check(name, result.returncode == 0, (result.stdout + result.stderr)[-6000:])
        if result.returncode:
            break
        record = json.loads(result.stdout)
        checker.check(name + ' complete output', isinstance(record, dict) and len(record) >= 6)
        (output / (name + '.json')).write_text(result.stdout)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
