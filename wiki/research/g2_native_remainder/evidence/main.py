"""Exact finite native-remainder evidence; no infinite supplier is asserted.

From the repository root: uv run --no-sync python
wiki/research/g2_native_remainder/evidence/main.py
Default: all binary cylinders through 18 blocks, periodic guide lengths through
8 for 2000 output steps, exact retained orbit/clock/inverse/depth controls,
symbolic carry and inverse certificates, and 544 targeted HB witnesses.
--quick reduces only the binary and periodic search ranges.
"""

from __future__ import annotations

from fractions import Fraction

from util import (
    banks,
    height_budget,
    inverse,
    native,
    obligations,
    orbit_depth,
    periodic_budget,
    rational,
    retained_states,
    word_controls,
    zero_dilation,
)
from util.obligations import require

from tools import Checker, evidence_parser


def exact_orbits():
    for z, endpoint, pd0, pd7, visited in (
        (15839115449864164444, 30069570736851499688, 6, 9, 78212),
        (34668871856303618728, 65816686414701401180, 9, 6, 77787),
    ):
        trace = orbit_depth.to_cycle(z)
        require(trace is not None, 'inverse fixture reaches an exact cycle')
        values, cycle = trace
        depths, envelopes = orbit_depth.discounted_depths(values, cycle)
        require(values[7] == endpoint, 'inverse endpoint')
        require(z % 3**6 == 1, 'ternary entrance guard')
        expected = native.MAC[0 if pd0 == 6 else 1]
        require(native.word_data(z, 7)[1] == expected, 'inverse fixture native word')
        require(envelopes[0] == 3 * depths[0] == pd0, 'initial full pd')
        require(envelopes[7] == 3 * depths[7] == pd7, 'endpoint full pd')
        require(3**40 < z <= 3**41, 'whole original ternary-height budget')
        result = inverse.splice(endpoint, z, 46)
        require(result['status'] == 'exhausted', 'all-length inverse exhaustion')
        require(result['visited'] == visited, 'inverse coverage')

    for z, at56, at60, transient in (
        (42663920682412258583204444, (3, 9), (2, 6), 422),
        (4333054444307495012356700, (1, 40), (16, 48), 452),
    ):
        trace = orbit_depth.to_cycle(z)
        require(trace is not None, 'depth fixture reaches an exact cycle')
        values, cycle = trace
        depths, envelopes = orbit_depth.discounted_depths(values, cycle)
        require(cycle == transient, 'depth fixture transient')
        require((depths[56], envelopes[56]) == at56, 'full depth at 56')
        require((depths[60], envelopes[60]) == at60, 'full depth at 60')
        if at60[0] == 16:
            require(values[60] == 773805919484904144896, 'depth witness value')

    original = 42663920682412258583204444
    require(
        native.word_data(original, 84)[1]
        == ''.join(native.MAC[int(b)] for b in '000011101000'),
        'twelve-block input of the depth control',
    )
    require(
        (13 * original - 172) // 128 == 4333054444307495012356700,
        'depth control uses the actual temporal remainder',
    )

    values, cycle = orbit_depth.to_cycle(4, sign=-1)
    require(values == [4, 6, 9] and cycle == 0, 'minus cycle')
    times = orbit_depth.odd_clock(values, cycle)
    eta = [t - 7 * i for i, t in enumerate(times)]
    for i in range(len(eta)):
        for k in range(len(eta) - i):
            require(
                0 <= eta[i + k] - eta[i] <= Fraction(k + 1, 2),
                'minus cycle satisfies the finite delay-cone test',
            )


def exact_banks():
    result = banks.main()
    require(result['source_cycle_start'] == 69, 'source 27 cycle closure')
    require(
        result['largest_pd'] == dict(time=45, z=4617, depth=0, D3=0),
        'source 27 full-future pd record',
    )
    final = result['coupled_height_clock']['final_pool_test']
    require(
        (final['source_odds'], final['best_output_time'], final['best_lag'])
        == (33, 65, 20),
        'complete smaller-bank clock failure',
    )
    require(final['cost_squared'] == '30786325577728/4617', 'exact bank cost')
    require(
        len(result['coupled_height_clock']['rows']) == 11,
        'all height-remainder transitions available in the fixture',
    )
    require(
        result['complete_smaller_portfolios']['0']
        == dict(m=15, time=4, z=81, depth=0, D3=0),
        'complete bank maximum attained at a full pd point',
    )
    last = result['guarded_reflections'][-1]
    require(
        (
            last['horizon'],
            last['exit_time'],
            last['exit_value'],
            last['remainder'],
            last['output_steps_to_cycle'],
            last['output_maximum'],
        )
        == (45, 4, 48, 8, 10, 27),
        'finite last-exit failure',
    )


def actual_clocks():
    result = native.main()
    rows = result['odd_clock'][1]['rows'][:3]
    require(
        [row['length'] for row in rows] == [8, 7, 6], 'actual alternating clock reset'
    )
    require(
        [(row['a'], row['b']) for row in rows]
        == [('1/2', '2'), ('1/2', '5'), ('1', '22')],
        'reset retains intercept debt',
    )
    for input_word, output_word in zip(native.MAC, ('1100111', '0111110')):
        residue = native.residue(input_word + '11')
        z = residue + 512 * ((5 - residue) * pow(512, -1, 9) % 9)
        require(z % 36 == 32, 'guarded recoding entrance')
        w = (17 * z - 76) // 36
        require(36 * w == 17 * z - 76, 'integral guarded recoding')
        require(native.word_data(w, 7)[1] == output_word, 'exact recoding parity guard')


def exact_dilation():
    result = zero_dilation.main()
    require(result['rounding_tests']['words'] == 171, 'rounding schedule coverage')
    require(
        result['rounding_tests']['native_times'] == 116240,
        'rounding native-time coverage',
    )


def prefix_budget(quick):
    depth = 14 if quick else 18
    result = height_budget.test_bank(depth)
    require(result['first_failure'] is None, 'no failed HB cylinder in declared range')
    for row in result['by_depth']:
        require(
            row['tested'] == 2 ** row['depth'] and row['failed'] == 0,
            f'complete binary cylinders at length {row["depth"]}',
        )
    witness = result['worst']
    require(
        (
            witness['bits'],
            witness['z'],
            witness['R'],
            witness['event'],
            witness['source_zero'],
            witness['output_zero'],
        )
        == ('011110', 61570880604, 6253292560, 9, 34, 15),
        'largest-ratio witness in the declared range',
    )
    print(
        f'  HB: {sum(r["tested"] for r in result["by_depth"])} cylinders, '
        f'lengths 2 through {depth}; finite support only'
    )


def periodic_budget_check(quick):
    period, steps = (4, 400) if quick else (8, 2000)
    result = periodic_budget.search(period, steps)
    require(result['status'] == 'no_counterexample_in_test', 'periodic-guide search')
    require(result['tested'] == 2 ** (period + 1) - 2, 'all periodic words in range')
    if not quick:
        require(result['exact_lifts'] == 12861, 'exact positive-lift coverage')
    print(
        f'  HB guides: {result["tested"]} periodic words, {steps} steps each, '
        f'{result["exact_lifts"]} exact lifts; finite support only'
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    result = Checker()
    legs = [
        (
            'actual switches, variable clocks, and depth-witness discovery',
            actual_clocks,
        ),
        ('full-future depth fixtures and all-length inverse exhaustion', exact_orbits),
        (
            'rational 01 and 10 controls',
            lambda: [rational.scan(b) for b in ([0, 1], [1, 0])],
        ),
        ('opposite-horn word control', word_controls.main),
        (
            'record products, height clocks, complete source-27 bank, and sign controls',
            exact_banks,
        ),
        ('zero-event dilation, rounding, and guarded native recodings', exact_dilation),
        (
            'paid positive carry, original price, and count-cone controls',
            retained_states.carry,
        ),
        ('complete ternary recoding phase certificate', retained_states.phase_table),
        (
            'complete shortest-bridge certificate and changed-word identities',
            retained_states.inverse_paths,
        ),
        ('all-length changed-word inverse price banks', retained_states.inverse_prices),
        (
            'targeted original-height witnesses and exact minimum completions',
            retained_states.targeted_hb,
        ),
        ('exhaustive finite original-height budget', lambda: prefix_budget(args.quick)),
        (
            'periodic-guide original-height search',
            lambda: periodic_budget_check(args.quick),
        ),
    ]
    for name, run in legs:
        try:
            run()
        except Exception as error:
            result.check(name, False, f'{type(error).__name__}: {error}')
        else:
            result.check(name, True)
    result.check(
        'all internal exact obligations ran without failure', obligations.checks.passed
    )
    return result.finish()


if __name__ == '__main__':
    raise SystemExit(main())
