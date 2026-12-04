"""Reconstruct finite coarsening certificates and scoped counterexamples.

Run from the repository root with uv run --no-sync python <this path>.
All exact checks use integer fourth-root enclosures and rational arithmetic.
The helpers reconstruct their inputs from explicit integers and rational
allowances; no discovery output or cached success is an input. Universal
conclusions require the separate author arguments. The all-interval suppliers
remain open. Sequential, single threaded, below 2 GiB; --quick has the same
exact domain. Only ignored output/ is written. Checks remain active under -O.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    data = {}
    flags = ['-O'] if sys.flags.optimize else []
    helpers = ('geometry', 'capped_witness', 'exact_terminal',
               'paid_certificate', 'retained_atom_prices')
    for name in helpers:
        log_path = output / (name + '.log')
        try:
            (output / (name + '.json')).unlink(missing_ok=True)
            with log_path.open('w') as log:
                subprocess.run([sys.executable, *flags,
                                str(HERE / 'util' / (name + '.py'))],
                               check=True, stdout=log, stderr=subprocess.STDOUT)
            data[name] = json.loads((output / (name + '.json')).read_text())
            checker.check(name + ': exact obligations', True)
        except Exception as exc:
            checker.check(name + ': exact obligations', False,
                          f'{exc}; fresh details in {log_path}')
    if len(data) != len(helpers):
        return checker.finish()
    geometry = data['geometry']
    checker.check('original endpoint and complete ancestry domains',
                  geometry['endpoint_counterexample']
                  == {'start': 27, 'source': 27, 'M': 2, 'image': 31}
                  and [r['root'] for r in geometry['ancestry']]
                  == [1, 27, 31, 63728127]
                  and [r['K'] for r in geometry['projection_bands']]
                  == list(range(2, 13)))
    capped = data['capped_witness']
    checker.check('actual no-heavy counterexample retains all active runs',
                  (capped['N'], capped['clock'], capped['heavy_tail']) == (615, 20, 0)
                  and capped['active_runs'] == list(range(1, 9)))
    terminal = data['exact_terminal']
    checker.check('three full-horizon finite interval certificates',
                  [(r['N'], r['cut'], r['positive_coefficients'])
                   for r in terminal['certificates']]
                  == [('615', 256, 45), ('1229/2', 256, 45), ('1024', 256, 45)])
    checker.check('shared-tail counterexample is explicitly a relaxation',
                  terminal['zero_heavy_relaxation']['pure_selected_merger_classes'] == 48
                  and terminal['zero_heavy_relaxation']['pool_count'] == 231)
    paid = data['paid_certificate']
    checker.check('two exact priced packets and their limited positive support',
                  [(r['N'], r['cut'], r['eta_total']) for r in paid['packets']]
                  == [(615, 112, '1341/1000'), (1024, 104, '643/500')]
                  and all(not row['positive_nonbase_states']
                          for p in paid['packets'] for row in p['rows']))
    prices = data['retained_atom_prices']
    checker.check('fixed original witnesses and arbitrary-precision moving family',
                  [r['E'] for r in prices['retained']]
                  == [13, 20, 27, 31, 63728127, 319804831]
                  and [r['K'] for r in prices['moving_all_odd']] == [4, 10, 20, 40]
                  and prices['moving_all_odd'][-1]['state'] > 2**64)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
