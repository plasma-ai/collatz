"""Paid literal schedules, exact failure certificates, and their tested repairs.

Full mode includes the 11980555-occurrence pre-floor bank. Quick mode omits
only that absence/minimum test. Every other finite domain is recomputed.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from renewal_support import lit, output_path
import accumulated_chain
import determinant_renewal
import initial_storage
import lifetime_cover
import mesh_pair
import native_repairs
import second_handoff
import signed_census
import storage_factor


def save(name, data):
    output_path(name + '.json').write_text(
        json.dumps(data, default=str, indent=2) + '\n'
    )


def storage():
    controls = storage_factor.controls()
    lit.need(
        sum(z['checked'] for z in controls) == 7200, 'full factorization control domain'
    )
    strict = storage_factor.countertest()
    lit.need(
        strict is not None
        and (strict['start'], strict['end']) == (63, 73)
        and strict['path_counts'] == dict(strict=0, mixed=2),
        'independent 128-assignment strict-cover counterexample and mixed repair',
    )
    mixed = storage_factor.mixed_countertest()
    lit.need(
        (mixed['start'], mixed['end'], mixed['covered_until'], mixed['repaired_level'])
        == (69, 79, 76, 4)
        and mixed['bridge']['descriptor'] == (76, 53, 82, 62, 3),
        'pointwise mixed-cover counterexample, budget repair and new literal bridge',
    )
    z = initial_storage.run()
    lit.need(
        z['candidates'] == 231 and z['B0'] == F(325, 1835008),
        'global one-row box and entry credit',
    )
    lit.need(
        z['ratio'] == F(18097346032118947639927, 14519605198642479104000),
        'global first-credit exclusion with its exact cost',
    )
    save(
        'storage',
        dict(
            controls=controls,
            strict_counterexample=strict,
            mixed_counterexample=mixed,
            initial=z,
        ),
    )


def schedules():
    results = []
    pins = [
        (1077, 1066, 91, 92),
        (506, 504, 53, 54),
        (1313, 1307, 99, 100),
        (16, 15, 22, None),
    ]
    for spec, pin in zip(lifetime_cover.SPECS, pins, strict=True):
        z = lifetime_cover.run(spec)
        lit.need(
            (
                z['occurrences'],
                z['distinct'],
                z['mixed']['baseline']['until'],
                z['actual_exit'],
            )
            == pin,
            'complete declared vertex/conductor domain and all-letter coverage',
        )
        if spec['p'] == 3:
            lit.need(
                z['budget']['optimal_ratio'] == z['budget']['pointwise_ratio'] < 1,
                'finite strict optimum attains the universal pointwise lower bound',
            )
            lit.need(
                z['actual_exit'] >= z['end'],
                'the declared horizon precedes actual descent',
            )
        results.append(z)
    chain = accumulated_chain.run()
    lit.need(
        chain['cumulative_J'][90] < 1 < chain['cumulative_J'][91],
        'persistent pair expiry and stored-single repair differ',
    )
    save('schedules', dict(domains=results, chain=chain))


def determinant():
    z = determinant_renewal.run()
    lit.need(
        (z['occurrences'], z['distinct']) == (1077, 1066), 'declared determinant bank'
    )
    lit.need(
        [r['eligible_rows'] for r in z['reports']] == [189, 246, 207, 90, 82],
        'complete square-price boxes',
    )
    lit.need(
        sum(r['counts']['pairs'] for r in z['reports']) == 76548,
        'every independent pair checked',
    )
    lit.need(
        all(
            r['counts']['core_below_height']
            == r['counts']['d09']
            == r['counts']['d05']
            == 0
            for r in z['reports']
        ),
        'determinant criteria fail throughout the stated domain',
    )
    save('determinant', z)


def intrinsic():
    signed = signed_census.run()
    lit.need(
        [z['t'] for z in signed['cases']] == [71, 81, 86, 91],
        'all declared short odd-gap full-pd cuts',
    )
    lit.need(
        all(z['complete_for_this_basis'] and z['J'] > 1 for z in signed['cases']),
        'complete fixed-basis output minima fail reset credit',
    )
    chain = accumulated_chain.run()
    scale = chain['cumulative_J'][70]
    lit.need(
        signed['cases'][-1]['J'] * scale < F(1, 50),
        'actual accumulated credit pays signed output at 91',
    )
    save('intrinsic', dict(signed=signed, mesh=mesh_pair.run()))


def native():
    pulls = native_repairs.two_cut()
    lit.need(
        sum(len(z['tests']) for z in pulls) == 98,
        'complete declared two-cut fixture list',
    )
    runs = native_repairs.runs()
    large = next(z for z in runs['native'] if z['n'] == 129999294555010143092735)
    at88 = next(z for z in large['run_ends'] if z['t'] == 88)
    lit.need(
        at88['Q'] < F(1, 20) and not at88['under_X'],
        'uncancelled odd-run core is charged',
    )
    save(
        'native',
        dict(
            pullbacks=pulls, odd_runs=runs, square_height=native_repairs.path_record()
        ),
    )


def complete_bank():
    z = second_handoff.run()
    lit.need(len(z['cuts']) == 12, 'every post-70 pre-floor full-pd cut')
    best = min(z['cuts'], key=lambda q: q['best_pair']['J'])
    lit.need(
        best['u'] == 71 and F(3076, 1000) < best['best_pair']['J'] < F(3077, 1000),
        'reset-credit failure of the complete declared literal bank',
    )
    one = min((q['tests'][0] for q in z['cuts']), key=lambda q: q['J'])
    lit.need(
        one['u'] == 79 and F(3515, 1000) < one['J'] < F(3516, 1000),
        'best next replacement with G held',
    )
    two = min((q['tests'][1] for q in z['cuts']), key=lambda q: q['J'])
    lit.need(
        two['u'] == 90 and F(550899, 1000) < two['J'] < F(550900, 1000),
        'best pair of two genuinely new originals',
    )
    save('complete_bank', z)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('exact storage factors and three false shortcuts', storage),
        ('four declared lifetime banks and the accumulated chain', schedules),
        ('complete determinant test in five price domains', determinant),
        ('intrinsic signed-output and common-cut checks', intrinsic),
        ('native odd-run and charged word-pullback repairs', native),
    ]
    if args.quick:
        print('QUICK: complete 11980555-occurrence pre-floor handoff bank omitted.')
    else:
        checks.append(
            ('complete second-handoff bank and its reset-credit failure', complete_bank)
        )
    for label, check in checks:
        print('Checking ' + label, flush=True)
        try:
            check()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
