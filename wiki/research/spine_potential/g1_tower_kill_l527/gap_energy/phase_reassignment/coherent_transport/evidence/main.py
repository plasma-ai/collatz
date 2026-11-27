"""Exact evidence for coherent packet prices and original-source transport.

Runs every declared finite domain; asymptotic arithmetic constants are not
computed or independently verified. Integer and Fraction comparisons decide
all finite inequalities. Logs are display only. No cached result is an input.
"""

import contextlib
import json
from pathlib import Path
import sys
import traceback

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import packet_checks as p
import transport_checks as t


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    steps = [
        ('audits', p.audits),
        ('trees_all', lambda: p.trees('trees_all')),
        ('strict_digits', p.strict_digits),
        ('nested_prefixes', p.nested_prefixes),
        ('nested_search', p.nested_search),
        ('relative_controls', p.relative_controls),
        ('loss_calibration', p.loss_calibration),
        ('generic_short', p.generic_short),
        ('packet_bound', p.packet_bound),
        ('shared', t.shared),
        ('phase_merge', t.phase_merge),
        ('fixture_lifts', t.fixture_lifts),
        ('first_split', t.first_split),
        ('digits', t.digits),
        ('digit_trees', t.digit_trees),
    ]
    for label, run in steps:
        print(f'Checking {label}', flush=True)
        try:
            with (output / f'{label}.json').open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    result = run()
                    print(json.dumps(result, indent=2))
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
