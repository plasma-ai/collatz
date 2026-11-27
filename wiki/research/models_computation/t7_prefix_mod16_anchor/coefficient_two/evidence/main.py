# evidence: manual
"""Check the coefficient-0..2 input and, in full mode, its UNSAT certificate.

--quick checks construction, exact shared rule/side-condition identity, the
shared gate/calibration/control replays and the actual variable map. It makes
no SAT/UNSAT claim. Full mode additionally requires assets/anchor.drat and an
external drat-trim executable, then actually replays that proof. A missing or
unfinished certificate fails full mode. No solver/discovery runs. Quick mode
takes seconds; the proof checker has a 900-second bound. Products go to output/.
"""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
SHARED = HERE.parents[1] / 'evidence'
OUTPUT = HERE / 'output'


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument('--drat-checker', default='drat-trim', help='Existing DRAT-trim executable or path.')
    args = parser.parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    flags = ['-O'] if sys.flags.optimize else []
    print('SCOPE: input construction and controls' + (' only; no satisfiability claim.' if args.quick else ' plus actual retained DRAT replay.'))
    try:
        for script in ('calibration.py', 'gate_check.py', 'control_check.py'):
            with (OUTPUT / (script + '.log')).open('w') as log:
                result = subprocess.run([sys.executable, *flags, str(SHARED / 'util' / script)],
                                        stdout=log, stderr=subprocess.STDOUT, timeout=120, check=False)
            checker.check(script + ' completed its declared checks', result.returncode == 0)
        with tempfile.TemporaryDirectory(prefix='rebuild_', dir=OUTPUT) as temporary:
            target = Path(temporary) / 'input'
            with (OUTPUT / 'generation.log').open('w') as log:
                result = subprocess.run([sys.executable, *flags, str(HERE / 'util/anchor.py'), 'generate', str(target)],
                                        stdout=log, stderr=subprocess.STDOUT, timeout=180, check=False)
            if checker.check('coefficient-2 generation completed', result.returncode == 0):
                for name in ('anchor.cnf', 'anchor.json'):
                    checker.check(name + ' equals the retained input byte for byte',
                                  (target / name).read_bytes() == (ASSETS / name).read_bytes())
        manifest = json.loads((ASSETS / 'anchor.json').read_text())
        reference = json.loads((SHARED / 'assets/anchor.json').read_text())
        checker.check('only the coefficient domain changes',
                      manifest['rules'] == reference['rules']
                      and manifest['side_constraints'] == reference['side_constraints']
                      and manifest['coefficients'] == [None, 0, 1, 2]
                      and manifest['dimension'] == 2 and manifest['label_modulus'] == 16
                      and manifest['symbols'] == 97)
        checker.check('decoder has three thresholds for every entry',
                      len(manifest['entries']) == 97
                      and all(len(item['ge']) == 2 and all(len(row) == 3 and all(len(v) == 3 for v in row) for row in item['ge']) for item in manifest['entries']))
        with (ASSETS / 'anchor.cnf').open() as source:
            checker.check('exact DIMACS shape and TRUE unit',
                          source.readline().strip() == 'p cnf 53137 278641'
                          and source.readline().strip() == '1 0')
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        checker.check('construction and control obligations completed', False, str(error))
    if args.quick:
        print('REDUCED SCOPE: proof replay omitted; no SAT/UNSAT result established.')
    else:
        proof = ASSETS / 'anchor.drat'
        program = shutil.which(args.drat_checker)
        has_proof = checker.check('complete retained proof is available', proof.is_file() and proof.stat().st_size > 0)
        has_checker = checker.check('external DRAT checker is available', program is not None)
        if checker.passed and has_proof and has_checker:
            log_path = OUTPUT / 'drat_check.log'
            try:
                with log_path.open('w') as log:
                    result = subprocess.run([program, str(ASSETS / 'anchor.cnf'), str(proof)],
                                            stdout=log, stderr=subprocess.STDOUT, timeout=900, check=False)
                statuses = [line.strip() for line in log_path.read_text(errors='replace').splitlines() if line.startswith('s ')]
                checker.check('DRAT refutation verified against exact retained CNF',
                              result.returncode == 0 and statuses == ['s VERIFIED'],
                              f'exit={result.returncode}, status={statuses}')
            except (OSError, subprocess.TimeoutExpired) as error:
                checker.check('DRAT refutation verified against exact retained CNF', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
