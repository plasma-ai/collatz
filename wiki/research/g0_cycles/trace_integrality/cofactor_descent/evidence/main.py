"""Exact evidence for band, boundary and coordinated cofactor descent limits.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py

Checks positive-word geometry, all declared boundary moves, seven members
of the unbounded-run family, complete correction classes and three ordinary
integer trajectory witnesses. All helpers run sequentially and are immune
to Python -O. Allow two minutes and one GiB; no network or private inputs.
The infinite statements also require the written mathematical reductions.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    for name in ('geometry', 'boundary', 'unbounded', 'halving', 'shadows', 'half_complete'):
        with (out / (name+'.log')).open('w') as log:
            result = subprocess.run([sys.executable, '-O', str(HERE/'util'/(name+'.py'))],
                                    stdout=log, stderr=subprocess.STDOUT, check=False)
        if not checker.check(name, result.returncode == 0):
            print((out/(name+'.log')).read_text()[-8000:])
            return checker.finish()
    geometry = json.loads((out/'geometry.json').read_text())
    checker.check('all normalized two-run seams', geometry['two_run_validity']['tested'] == 310269
                  and geometry['two_run_validity']['valid'] == 0)
    checker.check('all positive-word gap tests', geometry['semimodule_first_test']['positive_words'] == 27626)
    far = geometry['far_first_test']['named_262']
    checker.check('declared far controls', (far['count'], far['noncoprime'], far['not_mechanical'], far['width_failures'])
                  == (262, 185, 262, 50))
    family = json.loads((out/'unbounded.json').read_text())
    checker.check('family test domain', [r['K'] for r in family] == [7, 11, 17, 23, 41, 113, 307])
    full = json.loads((out/'half_complete.json').read_text())
    checker.check('complete half-lattice classes', [r['candidates'] for r in full] == [44, 846, 2601]
                  and all(not r['hits'] for r in full))
    shadows = json.loads((out/'shadows.json').read_text())
    checker.check('ordinary finite witnesses', [r['steps'] for r in shadows] == [6, 6, 7]
                  and all(not r['closed'] for r in shadows))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
