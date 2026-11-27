"""Exact guarded late-donor identities and scoped obstruction checks.

Run from the repository root with uv run --no-sync python and this path.
The default replays the 61- and 180-letter native certificates, arbitrary
odd coefficients and original entrances, all-canonical short-clock
inequalities, finite native-tail lifts, moving-cut reserve inequalities,
the stated complete three-phase donor panels and seven-phase price panel.
Inputs in assets/ are full native words and two exact ordinary-source
parameters; helpers also use ../source_selected/util/check_frontier.py.
Arithmetic is exact integers and Fractions. Dependencies are the standard
library and tools.Checker/evidence_parser. Runtime is normally below a
minute, with memory below 1 GiB. Outputs go only to ignored output/.

--part guards checks the two literal identities and arbitrary coefficients.
--part rigidity checks word bounds and reconstructs all finite tail inputs.
These finite checks support the written proofs and never prove universal
source coverage. Every failed obligation is nonzero under python -O.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--part', choices=['all', 'guards', 'rigidity'], default='all')
    args = parser.parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    commands = []
    if args.part in ('all', 'guards'):
        commands += [('verify_phase', []), ('general_macro', []), ('power_calibration', [])]
    if args.part in ('all', 'rigidity'):
        commands += [('unit_rigidity', []), ('tail_obstruction', [])]
    if args.part == 'all':
        commands += [('anchor_cost', []), ('moving_reserve', [])]
        commands += [
            ('phase_bank', ['--j', '0', '--T', '225']),
            ('phase_bank', ['--j', '1', '--T', '226']),
            ('phase_bank', ['--j', '37', '--T', '128']),
            ('phase_bank', ['--tail-horizon', '256', '--K', '6', '--T', '256']),
            ('phase_bank', ['--tail-horizon', '256', '--K', '6', '--T', '1024']),
            ('seventeen_price', []),
        ]
    flags = ['-O'] if sys.flags.optimize else []
    for index, (name, arguments) in enumerate(commands):
        log = output / f'{index}_{name}.log'
        with log.open('w') as stream:
            result = subprocess.run(
                [sys.executable, *flags, str(HERE / 'util' / (name + '.py')), *arguments],
                stdout=stream, stderr=subprocess.STDOUT,
            )
        if not checker.check(name + ' ' + ' '.join(arguments), result.returncode == 0,
                             '' if result.returncode == 0 else f'see output/{log.name}'):
            return checker.finish()
    if args.part in ('all', 'rigidity'):
        generated = json.loads((output / 'tail_obstruction.json').read_text())['rows']
        supplied = json.loads((HERE / 'assets/source_cases.json').read_text())['rows']
        actual = {(r['terminal_horizon'], r['K']): r for r in generated}
        checker.check('exact finite source input coverage',
                      {(r['terminal_horizon'], r['K']) for r in supplied} == {(256, 6), (256, 64)})
        for row in supplied:
            key = (row['terminal_horizon'], row['K'])
            checker.check(f'reconstructed original at {key}', row == actual[key])
    if args.part == 'all':
        for name, affordable, count, first in [
            ('phase_j0_T225', 671, 1, 61),
            ('phase_j1_T226', 674, 7, 180),
            ('phase_j37_T128', 380, 0, None),
            ('phase_tail256_K6_T256', 764, 0, None),
            ('phase_tail256_K6_T1024', 3068, 0, None),
        ]:
            row = json.loads((output / (name + '.json')).read_text())
            checker.check(name + ' exact bank result',
                          row['affordable_templates'] == affordable
                          and len(row['hits']) == count
                          and (min((r['t'] for r in row['hits']), default=None) == first))
        row = json.loads((output / 'seventeen_price.json').read_text())
        checker.check('complete slower-cycle price panel',
                      len(row['rows']) == 4 and row['literal_entrance_tests'] == 546
                      and all(r['templates'] == 14343 for r in row['rows'])
                      and [r['max_normalizer'] for r in row['rows']] == [8, 9, 10, 12])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
