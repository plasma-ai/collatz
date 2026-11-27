"""Exact finite checks for expanded donors and ordinary rational entrances.

From the repository root:
  uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py

Full deterministic coverage is described in the adjacent index. Arithmetic is
integer, Fraction and GMP; installed gmpy2 and the repository's exact residual
decoder are used. Retained inputs are three JSON witness files beside this
program. Each leg recomputes its obligations; disposable products go to output/.
This checks finite examples and algebraic identities, not universal occurrence,
the infinite proof arguments, eta separation, or convergence. Optimization flags
are propagated and checks remain active under python -O. No quick mode.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    suites = (
        ('residuals', ['pure', '32'], 'residuals.log'),
        ('residuals', ['offsets'], 'offsets.jsonl'),
        ('windows', ['400', '4'], 'windows.log'),
        ('invariants', [], 'invariants.log'),
        ('clock_checks', [], 'clock_checks.log'),
        ('certificate_checks', [], 'certificate_checks.log'),
        ('full_digits', [], 'full_digits.log'),
        ('entries', [], 'entries.log'),
        ('entry_audit', [], 'entry_audit.log'),
        ('entry_meetings', [], 'entry_meetings.log'),
        ('adaptive_entries', [], 'adaptive_entries.log'),
        ('transfer', [], 'transfer.log'),
        ('rational_certificate', [], 'rational_certificate.log'),
    )
    for module, args, log in suites:
        command = [sys.executable]
        if sys.flags.optimize:
            command.append('-' + 'O' * sys.flags.optimize)
        command += [str(here / 'util' / (module + '.py')), *args]
        with (output / log).open('w') as stream:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT)
        ok = result.returncode == 0
        detail = '' if ok else (output / log).read_text()[-3000:]
        checker.check(' '.join([module, *args]), ok, detail)
        if not ok:
            return checker.finish()
        if module == 'residuals' and args[0] == 'pure':
            fresh = json.loads((output / 'pure_donors.json').read_text())
            saved = json.loads((here / 'assets/pure_donors.json').read_text())
            checker.check(
                'complete residual table matches retained rows', fresh == saved
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
