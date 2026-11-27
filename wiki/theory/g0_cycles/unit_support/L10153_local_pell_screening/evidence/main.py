"""Rebuild L10153-L10156 exact witnesses and declared finite checks.

Default coverage: three modular witnesses; one exact logarithm certificate;
the full-index primitive-prime overlap and all literal controls; two complete
bounded-minimum classifications; 27,300 event identities and the three adaptive
seed patterns; symbolic quartic identities and rational descent controls.
No numerical proposal, cached success, or private input is used.
"""

from pathlib import Path
import contextlib
import json

from tools import Checker, evidence_parser
from util import adaptive, controls, local, padding, quartic


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    modules = (local, controls, padding, adaptive, quartic)
    for module in modules:
        alive = False
        try:
            module.check(False, 'deliberate failed obligation')
        except ArithmeticError:
            alive = True
        check.check(f'{module.__name__} guards survive optimization', alive)
    with (output / 'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        results = {m.__name__.split('.')[-1]: m.run() for m in modules}
    q = results['controls']
    check.check(
        'complete minimum domains',
        len(q['q5_maximal_mean_below_two']['all_starts']) == 14
        and len(q['q13_maximal_mean_below_two']['all_starts']) == 207,
    )
    check.check(
        'attained maximal below-two means',
        q['q5_maximal_mean_below_two']['threshold'] == '5/3'
        and q['q13_maximal_mean_below_two']['threshold'] == '8/5',
    )
    overlap = q['full_index_primitive_overlap']
    check.check(
        'full-index primitive overlap',
        overlap['valuations_at_181'] == [1, 1]
        and overlap['retained_7_valuations'] == [0, 1]
        and overlap['mismatch_mod11'] == [9, 7],
    )
    check.check(
        'literal sign multiplier and offset controls', len(q['literal_controls']) == 13
    )
    pad = results['padding']
    check.check('complete event identity domain', pad['event_checks'] == 27300)
    negative = pad['minus_minimum_bound']['odd_minima']
    five = pad['five_maximum_bound']['odd_minima']
    check.check(
        'all negative-map minimum candidates',
        [negative[n]['cycle'] for n in (1, 3, 5)] == [[1], [1], [5, 7]],
    )
    check.check(
        'all multiplier-five minimum candidates',
        [five[n]['cycle'] for n in (1, 3)] == [[1], [3, 9]],
    )
    check.check(
        'primitive finite seeded controls',
        [
            sum(x['tested'] for x in pad['five_seeded_controls'][n]['seeded'])
            for n in (43, 53, 61)
        ]
        == [414, 414, 52]
        and all(
            not x['hits']
            for n in (43, 53, 61)
            for x in pad['five_seeded_controls'][n]['seeded']
        ),
    )
    ad = results['adaptive']
    check.check(
        'full old conductor cancellation with residual denominators',
        ad['old_conductor'] == 295
        and ad['seed_count_order'] == 116
        and [int(r['reduced_denominator']).bit_length() for r in ad['records']]
        == [244, 121, 244],
    )
    qu = results['quartic']
    check.check(
        'all rational-operation controls are nonintegral',
        len(qu['tripling_controls']) == 8
        and all(not r['ordinary_integer_states'] for r in qu['tripling_controls']),
    )
    check.check(
        'both unrestricted integral descents fail integrality',
        all(
            r['smaller_t'] and not r['integral']
            for r in qu['generic_integral_descent_control']['outputs']
        ),
    )
    check.check(
        'fixed close-height witness',
        results['local']['near']['j'] == 59585329
        and results['local']['near']['J'] == 65519125,
    )
    (output / 'summary.json').write_text(json.dumps(results, indent=2) + '\n')
    print(
        'Finite witnesses and exact algebra only; full cyclic compatibility remains open.'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
