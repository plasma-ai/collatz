"""Replay exact run-series, primitive-height, sparse-selection and map controls.

Fourteen sequential probes retain their exact finite domains. Integer and
Fraction arithmetic checks the obligations; rounded logarithms are diagnostic.
The finite checks neither prove an infinite supplier nor verify Rochev's proof.
"""
from pathlib import Path
import json
import math
import os
import subprocess
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
NAMES = ('run_identity', 'tail_tests', 'partition_pade', 'period_two',
         'ladder_window', 'horizon', 'positive_cone', 'nonlinear_hankel',
         'normalized_hankel', 'sparse_positive', 'defect_test',
         'adaptive_indices', 'complete_controls', 'controls')


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def polynomial_rows(data):
    if isinstance(data, dict):
        if 'coefficients' in data and 'least_source' in data:
            yield data
        else:
            for child in data.values():
                yield from polynomial_rows(child)
    elif isinstance(data, list):
        for child in data:
            yield from polynomial_rows(child)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT) + os.pathsep + env.get('PYTHONPATH', '')
    env['PYTHONINTMAXSTRDIGITS'] = '1000000'
    flags = ['-O'] if sys.flags.optimize else []
    try:
        for name in NAMES:
            print('Checking', name, flush=True)
            result = subprocess.run([sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
                                    cwd=ROOT, env=env, capture_output=True, text=True)
            if not verdict.check(name, result.returncode == 0,
                                 result.stderr[-6000:] or result.stdout[-6000:]):
                return verdict.finish()
        run = read('run_identity')
        verdict.check('all run identities, including zero runs',
                      run['positive_sources'] == 2000 and run['full_prefix_identities'] == 16000
                      and run['zero_runs_seen'] == 8862)
        tails = read('tail_tests')
        verdict.check('full linear comparison domains', len(tails['shifted']) == 120
                      and len(tails['periodic']) == 80 and len(read('partition_pade')) == 135)
        period = read('period_two')
        verdict.check('published two-point application checks', len(period['collapse_checks']) == 5
                      and period['threshold_lower'] == '189/116'
                      and period['threshold_upper'] == '324/187'
                      and not period['published_theorem_proof_checked'])
        verdict.check('five finite ladders with arbitrary zero-run continuations',
                      len(read('ladder_window')) == 5 and all(r['continued_with_zero_runs']
                      for r in read('ladder_window')))
        horizon = read('horizon')
        verdict.check('complete bounded-source residue trees',
                      [r['nodes'] for r in horizon] == [584, 926, 1015, 1005]
                      and [r['max_N'] for r in horizon] == [41, 45, 38, 41]
                      and all(not r['C2_failures'] and r['unresolved_branches'] == 0 for r in horizon)
                      and horizon[0]['best']['M'] == 48333903
                      and horizon[0]['best']['depths'] == [4, 7, 8, 11, 8]
                      and all(r[k]['global_pd'].get('all_anchors_globally_pd')
                              for r in horizon for k in ('best', 'longest')))
        cone = read('positive_cone')
        verdict.check('positive-cone finite cover and unchanged sources',
                      cone['brute_cases'] == 511 and len(cone['negative_source_controls']) == 24)
        normalized = read('normalized_hankel')
        verdict.check('primitive normalized comparison domain', len(read('nonlinear_hankel')) == 40
                      and len(normalized) == 60
                      and all(r['positive_class_nonvanishing'] for r in normalized))
        sparse = read('sparse_positive')
        verdict.check('six simultaneous-positive selections through degree ten',
                      len(sparse) == 6 and sum(len(r['rows']) for r in sparse.values()) == 54)
        defects = read('defect_test')
        verdict.check('single and bounded defect domains', len(defects['single_defects']) == 7
                      and len(defects['bounded_defects']) == 20)
        covers = [r for rows in read('adaptive_indices').values() for r in rows]
        verdict.check('all 3596 fixed-endpoint index sets', len(covers) == 20
                      and sum(r['examined'] for r in covers) == 3596
                      and all(r['status_counts'] == {'ok': r['examined']} for r in covers))
        complete = read('complete_controls')
        verdict.check('complete words replay all shallow letters', len(complete) == 31
                      and len({r['word'] for r in complete}) == 9)
        controls = read('controls')
        verdict.check('actual positive, signed and multiplier-five controls',
                      len(controls['actual']) == 12 and len(controls['formal_regular']) == 2
                      and all(r['zeros'] == 0 for r in controls['endpoint_audit'])
                      and 28 == 27 + 1 and 8 == 9 - 1 and 32 == 25 + 7
                      and 3**3 < 2**5 < 5**3)
        audited = 0
        for name in ('normalized_hankel', 'sparse_positive', 'defect_test',
                     'adaptive_indices', 'complete_controls', 'controls'):
            for row in polynomial_rows(read(name)):
                coefficients = list(map(int, row['coefficients']))
                source = int(row['least_source'])
                evaluated = sum(c * source**k for k, c in enumerate(coefficients))
                divisor = 1 << row['v2_fixed_divisor']
                degree = max(k for k, c in enumerate(coefficients) if c)
                height = sum(map(abs, coefficients))
                valid = math.gcd(*coefficients) == 1 and source > 0
                valid = valid and evaluated % divisor == 0
                valid = valid and (not evaluated or divisor <= height * source**degree)
                valid = valid and (not row.get('positive_class_nonvanishing') or evaluated != 0)
                if not verdict.check('primitive polynomial and source norm: ' + name, valid):
                    return verdict.finish()
                audited += 1
        verdict.check('all source-coded polynomial records audited', audited == 179)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution', False)
    return verdict.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
