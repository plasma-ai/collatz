"""Exact finite evidence for native useful rows and bounded source ceilings.

Run from the repository root:
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

Checks the three strict ceiling inequalities using 160-bit Arb enclosures,
GE guard identities and refunds, bounded-edit rows, primitive periodic and
interleaved quotient obstructions, rational exit and exact cone certificates.
The default also enumerates normal binary recurrence prefixes through order
10. --quick omits that census and the finite GE guard search, but keeps every
filed counterexample and the certified ceiling bounds. Arithmetic is integer,
Fraction and python-flint; scipy LP only proposes exactly checked candidates.
Typical full runtime is several minutes, with one subprocess at a time.
Finite checks do not prove the uniform fixed-source supplier. Products are
disposable; exact witnesses are retained under assets/. No hash is an input.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE / 'output'
sys.set_int_max_str_digits(0)


def main():
    args = evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    jobs = [('finite_bounds', []), ('periodic_quotients', []),
            ('perturbations', []), ('structured_rows', []),
            ('monotone_cones', []), ('interleaved_quotient', ['48'])]
    if not args.quick:
        jobs += [('native_guard', []), ('normal_recurrences', ['1', '8']),
                 ('normal_recurrences', ['9', '10']),
                 ('interleaved_quotient', ['8', '16', '24', '32'])]
    print('Coverage:', 'filed bounds and counterexamples' if args.quick else
          'filed bounds, counterexamples and all stated finite censuses', flush=True)
    for name, arguments in jobs:
        label = '_'.join([name]+arguments)
        print('Checking', label, flush=True)
        with (OUT / (label+'.log')).open('w') as log:
            result = subprocess.run(
                [sys.executable, '-O', '-B', str(BASE/'util'/(name+'.py')), *arguments],
                stdout=log, stderr=subprocess.STDOUT, check=False)
        if not checker.check(label, result.returncode == 0):
            print((OUT/(label+'.log')).read_text()[-6000:])
            return checker.finish()

    def read(name):
        return json.loads((OUT/(name+'.json')).read_text())

    finite = read('finite_bounds')
    checker.check('declared finite coverage', len(finite['spanning']) == 84
                  and len(finite['minor_content']) == 79
                  and finite['contact_sign']['exact_algebraic_cases'] == 240)
    structured = read('structured_rows')
    checker.check('all bounded-edit test words',
                  structured['bounded_edits']['exhaustive_finite_words'] == 8148)
    checker.check('same-source one-extra-window repairs',
                  [x['pair'] for x in structured['one_extra_window']] ==
                  [[96, 193], [128, 257]])
    checker.check('finite rational exit preserves its scope',
                  structured['rational_counterexample']['forced_next_digit'] == 3
                  and not structured['rational_counterexample']['rational_original_positive'])
    periodic = read('periodic_quotients')
    kept_periods = json.loads((BASE/'assets/periods.json').read_text())
    checker.check('retained periodic inputs and primitive certificates',
                  [dict(k=x['k'], base=x['base'], primitive_cofactor=x['primitive_cofactor'])
                   for x in periodic] == kept_periods)
    checker.check('primitive periodic obstructions',
                  all(x['exceeds_4_to_k'] for x in periodic if x['k'] in [96, 128]))
    perturbations = read('perturbations')
    checker.check('all 34 same-original perturbation horizons',
                  len(perturbations) == 16
                  and sum(len(x['records']) for x in perturbations) == 34
                  and all(r['selected']['robust_for_y_ge_1']
                          for x in perturbations for r in x['records']))
    interleaved = read('interleaved_quotient_48')
    case = interleaved['tests'][0]
    kept = json.loads((BASE/'assets/interleaved_word.json').read_text())
    checker.check('retained interleaved word and primitive quotient',
                  interleaved['channels'] == kept['channels']
                  and case['channels'] == kept['choices'] and case['word'] == kept['word']
                  and case['primitive_quotient'] == kept['primitive_quotient'])
    checker.check('strict primitive quotient obstruction',
                  case['k'] == 431 and case['R'] == 862
                  and case['l1'] > 2**948 and case['remainder_l1_operator'] == 8
                  and case['proper_short_span_certified'])
    checker.check('all three native repairs and full refunded prices',
                  all(x['robust_for_y_ge_1'] and not x['paid']['raw_price_less_than_floor']
                      for x in case['ratio_repairs'])
                  and [(x['paid']['ambient_K'],
                        x['paid']['guaranteed_K_after_refund'],
                        x['paid']['actual_v2']) for x in case['ratio_repairs']] ==
                  [(3880,2590,3881), (9053,6043,9053), (14230,9500,14230)])
    cones = read('monotone_cones')
    kept_cones = json.loads((BASE/'assets/cones.json').read_text())
    checker.check('retained exact separating words',
                  cones['difference_search'][-1]['counterexample'] == kept_cones['difference']
                  and cones['positive_search'][-1]['counterexample'] == kept_cones['positive'])
    # Validate stored positive rows independently of whichever row LP proposes.
    for extension in kept_cones['extensions']:
        word = list(map(int, extension['word']))
        for cert in extension['cases']:
            row, R = cert['row'], cert['R']
            checker.check('stored extended-horizon cone relation',
                          len(row) == R+1 and any(row)
                          and all(sum(row[r]*word[r+j] for r in range(R+1)) == 0
                                  for j in range(5))
                          and all(sum(row[r:]) >= 0 for r in range(R+1)))
    if not args.quick:
        recurrences = read('normal_recurrences')+read('normal_recurrences_9_10')
        checker.check('normal-prefix census scope and ordinary result',
                      [x['h'] for x in recurrences] == list(range(1,11))
                      and all(x['ordinary_boundaries'] == 0 for x in recurrences)
                      and [x['positive_ge_1'] for x in recurrences[-2:]] == [5,4])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
