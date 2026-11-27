"""Rebuild finite positive-price, isotropic-choice and original-source controls.

Exact integer/rational arithmetic; dependencies: repository environment and
the parent charged-module/run-series helpers. Default is the complete
declared finite domain. Universal statements are proved in the claim pages.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import traceback
from tools import Checker, evidence_parser
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
OUT = HERE/'output'
NAMES = ('lemmas_zt', 'induction', 'isotropic_choices', 'winner_extensions',
         'auxiliary_first_tests', 'positive_duality', 'positive_certificate_ceiling',
         'growing_compression', 'integer_only_escape')
def read(name):
    return json.loads((OUT/(name+'.json')).read_text())
def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT)+os.pathsep+env.get('PYTHONPATH', '')
    flags = ['-O'] if sys.flags.optimize else []
    try:
        for name in NAMES:
            print('Checking', name, flush=True)
            r = subprocess.run([sys.executable, *flags, str(HERE/'util'/(name+'.py'))], cwd=ROOT, env=env, capture_output=True, text=True)
            (OUT/(name+'.log')).write_text(r.stdout+r.stderr)
            if not verdict.check(name, r.returncode==0, r.stderr[-5000:]):
                return verdict.finish()
        c = read('positive_certificate_ceiling')
        verdict.check('complete minimum and polynomial domains', c['lattice_cases']==2047 and c['polynomial_cases']==352485)
        g = read('growing_compression')
        verdict.check('twelve completed new-coordinate tests', len(g)==12 and not any(x['summary']['stopped_at_frontier_limit'] for x in g))
        i = read('isotropic_choices')
        verdict.check('nine complete isotropic search domains', len(i)==9 and [x['final_lattices'] for x in i[-3:]]==[1,147,615])
        verdict.check('eight finite integer/rational source controls', len(read('integer_only_escape'))==8)
        verdict.check('four bounded-source census domains', [x['count'] for x in read('induction')['census']]==[584,926,1015,1005])
        verdict.check('four exact two-place sign controls', len(read('two_place_sign_control'))==4)
    except Exception:
        traceback.print_exc()
        verdict.check('portable execution', False)
    return verdict.finish()
if __name__=='__main__':
    raise SystemExit(main())
