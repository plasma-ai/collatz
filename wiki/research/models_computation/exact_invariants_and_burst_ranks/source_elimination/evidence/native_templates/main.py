"""Author evidence for native inverse templates at their original source price.

The complete default reruns half/overlap identities, two positive guards,
nine normalized negative-center phases, two switched-center orders, the
positive-center first cut, fixed inner retunings c=1,2, both moving-cut
languages, and literal algebra/control fixtures. Infinite parameter coverage
uses the necessary bounds and monotone-cutoff arguments in the owning text;
the programs recompute their finite certificates. There is no all-word,
all-source, unrestricted-c, pillar, or Collatz conclusion.

Run from the repository root with uv run --no-sync python -O and this path.
Inputs are sibling late_boundary/assets/fixed_source.json and the retained
carry_lifting/util/interacting.py regression helper. No cached output is read.
Reports go only to ignored output/. All guards remain active under -O.
"""

import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import (common, first_tests, identity_checks, inner_retuning,
                  moving_cut, new_guards, normalized_centers,
                  positive_center_complete, two_centers)

HERE = Path(__file__).resolve().parent


def run_leg(checker, name, function, predicate):
    """Record a fresh result and make exceptions or coverage drift fail."""
    try:
        result = function()
        passed = bool(predicate(result))
        output = HERE/'output'
        output.mkdir(exist_ok=True)
        (output/(name+'.json')).write_text(json.dumps(result, indent=2)+'\n')
    except Exception as error:
        return checker.check(name, False, f'{type(error).__name__}: {error}')
    return checker.check(name, passed, 'exact coverage and named witnesses')


def first_coverage(r):
    rows = r['source_rows']
    reg = r['regressions']
    return (r['identity_checks'] == 671 and len(rows) == 4
            and [x['j'] for x in rows] == ['0', '1', '25', str(common.DATA['j'])]
            and all(x['original']['native'] and x['original']['L'] == 0
                    and x['original']['K'] == 0 and x['half']['native']
                    and x['half']['residue'] % 3 == 1 and not x['half']['pays']
                    and x['partial']['native'] for x in rows)
            and rows[2]['calibration']['native'] and rows[2]['calibration']['pays']
            and not rows[3]['calibration']['native']
            and reg['meeting'] == 167 and reg['clocks'] == [23, 26]
            and reg['inverse_odd_normalized_rank'] == 112
            and len(reg['all_smaller_canonical_ranks_checked']) == 10
            and reg['R4_cut1'] == 5 and reg['R4_cut4'] == 2
            and len(r['controls']) == 4)


def guard_coverage(r):
    classes = r['classes']
    return (r['identity_and_positive_checks'] == 22
            and r['control_identity_checks'] == 108
            and len(r['trit_transport_checks']) == 8
            and set(classes) == {'double_reserve', 'lift_and_reserve'}
            and [classes[k]['j0'] for k in ('double_reserve', 'lift_and_reserve')] == [7, 156]
            and all(x['period'] == 243 and x['base']['native']
                    and x['base']['pays'] and x['base']['O'] == 29
                    and x['base']['E'] == 14 and not x['fixed_source']['native']
                    for x in classes.values())
            and [classes[k]['fixed_source']['failed_letter']
                 for k in ('double_reserve', 'lift_and_reserve')] == [38, 39]
            and len(r['ordinary_guards']) == 2
            and all(len(x['samples']) == 20 for x in r['ordinary_guards']))


def normalized_coverage(r):
    phases = {-4, -6, -16, -24, -36, -54, -40, -60, -90}
    configurations = {(s, h) for s in ('jstar', 'j25') for h in phases}
    outer = r['outer_certificates']
    return (len(outer) == 18
            and {(x['source'], x['h']) for x in outer} == configurations
            and len(r['rows']) == 421
            and max(x['cutoff_r'] for x in r['rows']) == 187
            and sum(x['cutoff_k']-1 for x in outer) == len(r['rows'])
            and all(len(x['checked_least_exponents']) == x['cutoff_r']+1
                    for x in r['rows'])
            and not r['affordable_candidates'] and not r['payers'])


def switched_coverage(r):
    rows = r['rows']
    configurations = {(s, h1, h2) for s in ('jstar', 'j25')
                      for h1, h2 in ((-4, -16), (-16, -4))}
    return (len(rows) == 4
            and {(x['source'], x['h1'], x['h2']) for x in rows} == configurations
            and [len(x['inner']) for x in rows] == [1222, 1221, 19, 20]
            and sum(len(x['inner']) for x in rows) == 2482
            and all(len(x['middle']) == x['cutoff_k']-1
                    and sum(y['cutoff_l']-1 for y in x['middle']) == len(x['inner'])
                    for x in rows)
            and not r['candidates'] and not r['payers'])


def positive_coverage(r):
    rows = r['rows']
    return ([x['source'] for x in rows] == ['jstar', 'j25']
            and [x['cutoff_v'] for x in rows] == [187, 28]
            and sum(len(x['inner']) for x in rows) == 215
            and all(len(x['inner']) == x['cutoff_v'] for x in rows)
            and max(y['cutoff_w'] for x in rows for y in x['inner']) == 188
            and all(len(y['checked_least_exponents']) == y['cutoff_w']+1
                    for x in rows for y in x['inner'])
            and not r['candidates'] and not r['payers']
            and r['positive_control_j156']['native']
            and r['positive_control_j156']['canonical']
            and r['positive_control_j156']['pays'])


def inner_coverage(r):
    rows = r['rows']
    configurations = {(s, h1, h2, c) for s in ('jstar', 'j25')
                      for h1 in (-4, -16) for h2 in (-4, -16) for c in (1, 2)}
    return (r['identity_checks'] == 233 and len(rows) == 16
            and {(x['source'], x['h1'], x['h2'], x['c']) for x in rows} == configurations
            and sum(len(x['inner']) for x in rows) == 14586
            and all(len(x['middle']) == x['cutoff_k']-1
                    and sum(y['cutoff_l']-1 for y in x['middle']) == len(x['inner'])
                    for x in rows)
            and not r['candidates'] and not r['payers'])


def moving_coverage(r):
    for key, count, maxima, offset in (
            ('direct', 124, [193, 30], 0), ('partial', 230, [196, 29], 1)):
        result = r[key]
        rows = result['rows']
        if not ([x['source'] for x in rows] == ['jstar', 'j25']
                and [x['cutoff_t'] for x in rows] == [95, 15]
                and [max(y['cutoff_q'] for y in x['per_cut']) for x in rows] == maxima
                and all(len(x['per_cut']) == x['cutoff_t']-offset for x in rows)
                and len(result['candidates']) == count
                and sum(len(y['candidates']) for x in rows for y in x['per_cut']) == count
                and not result['payers']
                and all(not x['pays'] for x in result['candidates'])):
            return False
    return True


def identity_coverage(r):
    return (r['algebra_checks'] == 1620 and r['synthetic_native_fixtures'] == 432
            and r['moving_clock_checks'] == 26 and len(r['period_checks']) == 4
            and len(r['original_source_outer_log_values']) == 20
            and [x['least_c'] for x in r['original_source_outer_log_values'][:2]] == [4624, 2453]
            and len(r['controls']) == 4
            and len(r['relational_funnel']['fixtures']) == 22)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    run_leg(checker, 'ternary_lift_controls', common.lift_controls,
            lambda r: r == {'exhaustive_small_units': 728, 'cutoff_controls': 5})
    legs = [
        ('first_tests', first_tests.run_checks, first_coverage),
        ('new_guards', new_guards.run_checks, guard_coverage),
        ('normalized_centers', normalized_centers.run_checks, normalized_coverage),
        ('two_centers', two_centers.run_checks, switched_coverage),
        ('positive_center_complete', positive_center_complete.run_checks, positive_coverage),
        ('inner_retuning', inner_retuning.run_checks, inner_coverage),
        ('moving_cut', moving_cut.run_checks, moving_coverage),
        ('identity_checks', identity_checks.run_checks, identity_coverage),
    ]
    for name, function, predicate in legs:
        run_leg(checker, name, function, predicate)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
