"""Replay uniform hull bounds, compatible closures and exact failed repairs.

From the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/main.py

The full deterministic run uses exact integers and fractions. It rebuilds the
retained native control words, canonical sources, mixed-depth cylinder data,
finite cycle bound, uniform hull tests, stitched witnesses and all 47 phases
used by the finite-layer reduction. Expected runtime is a few minutes or less.
The imported base parser and its mathematical limitations are stated in the
evidence index. --quick retains the complete domain. Under -O the same checks
run. These tests do not prove general irrationality, all-input coverage or C.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)


def run_leg(module, fixture):
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command.append(str(HERE / 'util' / (module + '.py')))
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode:
        raise ValueError(result.stdout[-3000:] + result.stderr[-3000:])
    fresh = json.loads((HERE / 'output' / (fixture + '.json')).read_text())
    retained = json.loads((HERE / 'assets' / (fixture + '.json')).read_text())
    if fresh != retained:
        raise ValueError('Fresh mathematical witnesses differ from fixture: ' + fixture)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    (HERE / 'output').mkdir(exist_ok=True)
    for module, fixture in [('probe', 'diagnostics'),
                            ('quotient_lift', 'quotient_lift'),
                            ('thue_morse_hull', 'thue_morse_hull'),
                            ('hull_layers', 'hull_layers')]:
        try:
            run_leg(module, fixture)
        except (ValueError, OSError, ArithmeticError, subprocess.SubprocessError) as error:
            checker.check(fixture, False, str(error))
        else:
            checker.check(fixture, True)
        print('Completed:', fixture, flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
