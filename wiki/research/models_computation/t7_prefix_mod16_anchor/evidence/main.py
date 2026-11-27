"""Replay the finite input construction, calibrations and known control cycles.

Full scope: regenerate and compare the exact CNF and variable/rule map, replay
14 matrix calibrations, exhaust 1296 gate assignments, and check the two
known cyclic controls plus a rejected strict-matrix candidate. Expected runtime:
seconds. No SAT solver or proof checker runs. No satisfiability certificate is
retained, so successful input checks establish neither SAT nor UNSAT. There is
no reduced/quick mode. All generated products are disposable under output/.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
UTIL = HERE / 'util'
OUTPUT = HERE / 'output'


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    print('SCOPE: input construction, calibrations and controls; no SAT/UNSAT certificate.')
    for script in ('calibration.py', 'gate_check.py', 'control_check.py'):
        flags = ['-O'] if sys.flags.optimize else []
        with (OUTPUT / (script + '.log')).open('w') as log:
            try:
                result = subprocess.run(
                    [sys.executable, *flags, str(UTIL / script)],
                    stdout=log, stderr=subprocess.STDOUT, timeout=120, check=False,
                )
                checker.check(script + ' completed its declared checks', result.returncode == 0)
            except (OSError, subprocess.TimeoutExpired) as error:
                checker.check(script + ' completed its declared checks', False, str(error))
    try:
        with tempfile.TemporaryDirectory(prefix='rebuild_', dir=OUTPUT) as temporary:
            target = Path(temporary) / 'input'
            flags = ['-O'] if sys.flags.optimize else []
            with (OUTPUT / 'generation.log').open('w') as log:
                result = subprocess.run(
                    [sys.executable, *flags, str(UTIL / 'anchor.py'), 'generate', str(target)],
                    stdout=log, stderr=subprocess.STDOUT, timeout=180, check=False,
                )
            if checker.check('exact instance generation completed', result.returncode == 0):
                checker.check('retained CNF equals regenerated CNF byte for byte',
                              (target / 'anchor.cnf').read_bytes() == (ASSETS / 'anchor.cnf').read_bytes())
                checker.check('retained rule and variable map equals regeneration',
                              (target / 'anchor.json').read_bytes() == (ASSETS / 'anchor.json').read_bytes())
        manifest = json.loads((ASSETS / 'anchor.json').read_text())
        checker.check('exact T7/M16 dimension-2 coefficient domain',
                      manifest['system'] == 'T7' and manifest['label_modulus'] == 16
                      and manifest['dimension'] == 2 and manifest['homogeneous_dimension'] == 3
                      and manifest['coefficients'] == [None, 0, 1, 2, 3, 4])
        checker.check('97 symbols and exact A/B/D coverage',
                      manifest['symbols'] == 97
                      and {g: len(r) for g, r in manifest['rules'].items()} == {'A': 96, 'B': 3, 'D': 64})
        with (ASSETS / 'anchor.cnf').open() as source:
            checker.check('DIMACS counts match the retained map',
                          source.readline().strip() == f'p cnf {manifest["variable_count"]} {manifest["clause_count"]}')
            checker.check('TRUE variable is explicitly fixed', source.readline().strip() == '1 0')
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        checker.check('input construction and shape checks completed', False, str(error))
    print('The bounded solver outcome remains UNKNOWN; these checks do not change it.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
