"""Exact original-source carry tests, using integer and Fraction arithmetic.

Checks six graph identities and guards; twelve return certificates; prescribed
positive completions in residues 0 and 1 modulo 3; Mersenne box prices; native
signed/quinary cycles; translated rational cycles, full depth envelopes and
finite renewal inequalities. Run the full declared domain; there is no quick
mode. Expected runtime is under two minutes on an ordinary workstation.
Finite rational or integer prefixes never certify an infinite H2 supplier.

Command from the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L4673_paid_translate_bank_escape/evidence/main.py
"""

from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
LEGS = (
    'graph_tiles',
    'families',
    'return_certificates',
    'odd_acquisition',
    'mersenne_box',
    'translated_sources',
    'periodic_tails',
    'translate_census',
    'annulus_checks',
    'bank_escape',
    'depth_escape',
    'shadow_checks',
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(HERE / 'util'))
    for name in LEGS:
        with (output / f'{name}.log').open('w') as log:
            try:
                with redirect_stdout(log):
                    runpy.run_path(
                        str(HERE / 'util' / f'{name}.py'), run_name='__main__'
                    )
            except Exception as exc:
                traceback.print_exc(file=log)
                checker.check(name, False, str(exc))
            else:
                checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
