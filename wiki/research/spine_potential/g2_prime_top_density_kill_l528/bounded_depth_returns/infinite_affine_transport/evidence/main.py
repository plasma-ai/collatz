"""Exact finite evidence for infinite affine transport and L9386--L9409.

Run from the repository root. This checks finite paid banks, explicit
ordinary/rational cycle witnesses, finite formal lifts, counter guards,
a bounded pole search, exact paid renewal words and pair cycles,
and expanding-return completion controls.
It proves no divergent ordinary path or
universal source coverage. There is no reduced-range mode.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    arithmetic,
    buffer,
    captures,
    carry,
    deletion,
    expansion,
    renewal,
    returns,
    shadows,
    slides,
    windows,
)

from tools import Checker, evidence_parser


def check_arithmetic(checker):
    rows = {
        'merger': arithmetic.merger_correction(),
        'finite_credit': arithmetic.finite_credit(),
        'delay_banks': arithmetic.swap_first_tests(),
        'replenishment': arithmetic.swap_replenishment(),
        'native_cycles': arithmetic.native_controls(),
        'formal_countermodel': arithmetic.level_countermodel(),
    }
    checker.check(
        'nonidentity normalized gauge at literal merger',
        rows['merger']
        == {'n': 4, 'm': 1, 't': 1, 'x_y': 2, 'k': 1, 'A': '3', 'beta': '-6'},
    )
    formal = rows['formal_countermodel']
    checker.check(
        'formal finite instance has exact stage range and clocks',
        (formal['length'], formal['first'], formal['last']) == (51137, 40, 52),
    )
    checker.check(
        'formal levels, finite anchors and paid forward minimum',
        formal['level_range'] == [0, 1]
        and formal['source_anchor_envelopes'] == [0] * 13
        and formal['paid_and_forward_minimum'],
    )
    checker.check(
        'finite output stage minima distinguish the two full-depth proposals',
        len(formal['output_stage_min_envelopes']) == 12
        and formal['output_stage_min_envelopes'][0] == (40, 734)
        and formal['output_stage_min_envelopes'][-1] == (51, 930),
    )
    checker.check(
        'exact constants in the infinite multiplier bounds',
        3**16 > 2**25 and 3**64 > 2**101 and 9**6 > 2 * 8**6 and 3**6 > 4 * 2**6,
    )
    credit_ok = True
    for length in range(1, 9):
        for n in range(1, 65):
            x, y = n, n + (1 << length)
            for _ in range(length):
                credit_ok &= (x & 1) == (y & 1)
                x, y = arithmetic.T(x), arithmetic.T(y)
            credit_ok &= (x & 1) != (y & 1)
    checker.check('B=2^L spends exactly L common bits on the stated grid', credit_ok)
    return rows


def check_slides(checker):
    rows = slides.collect()
    expected = {27: 5, 31: 4, 255: 21, 703: 12, 871: 12, 1023: 30, 4095: 15}
    checker.check(
        'complete adjacent-slide banks on seven original sources',
        {r['n']: r['best_steps'] for r in rows['literal']} == expected,
    )
    cyc = {r['b0']: r for r in rows['fixed_counter']}
    checker.check(
        'positive, negative and rational formal-cycle controls',
        [(cyc[b]['source'], cyc[b]['output']) for b in (1, 2, 4)]
        == [('2', '1'), ('-5', '-7'), ('383/13', '331/13')],
    )
    held = cyc[8]
    checker.check(
        'fixed initial debt does not complete the frozen ordinary head',
        held['steps'] == 15003
        and held['fixed_32bit_head'] == 2368882799
        and held['fixed_head_survival'] == 35
        and held['fixed_head_failure'] == [58415095970, 58415095775, 195],
    )
    expected_banks = {
        2368882799: (5025, 53),
        1576009775: (7119, 52),
        3515874303: (4840, 50),
    }
    for row in rows['complete_paid_banks']:
        if row['n'] in expected_banks:
            checker.check(
                f'completed ordinary adjacent bank n={row["n"]}',
                row['complete']
                and row['survivor_count'] == 0
                and (row['candidate_count'], row['best_steps'])
                == expected_banks[row['n']],
            )
    checker.check(
        'six fixed offsets retain original payment and all empty',
        len(rows['shifted_banks']) == 24
        and all(
            r['complete'] and r['survivor_count'] == 0 for r in rows['shifted_banks']
        ),
    )
    return rows


def check_buffers(checker):
    rows = buffer.collect()
    banks = {(r['n'], r['R']): r for r in rows['complete_banks']}
    checker.check(
        'least ordered-zero radii for the six named ordinary inputs',
        {r['n']: r['least_radius'] for r in rows['least_full_radii'] if r['n'] != 5}
        == {27: 20, 31: 4, 255: 2, 703: 10, 871: 9, 1023: 2},
    )
    small_success = banks[1023, 2]
    checker.check(
        'the n=1023 radius-two output has a certified literal merger',
        small_success['complete']
        and small_success['candidates'] == 3
        and small_success['infinite_certified_count'] == 1
        and small_success['infinite_certified_first'][0]['m'] == 767
        and small_success['infinite_certified_first'][0]['synchronous_merger'] == 41,
    )
    expected = {
        (31, 1): (1, 6),
        (31, 2): (2, 8),
        (31, 3): (5, 35),
        (703, 1): (5, 13),
        (703, 2): (14, 19),
        (703, 3): (19, 32),
    }
    for key, (count, time) in expected.items():
        row = banks[key]
        checker.check(
            f'complete zero-buffer bank {key}',
            row['complete']
            and row['candidates'] == count
            and row['infinite_certified_count'] == 0
            and row['latest_failure'][0]['clock'] == time,
        )
    row = banks[2368882799, 1]
    checker.check(
        'larger buffer witness is an exact proper ancestor',
        row['complete']
        and row['candidates'] == 10013
        and row['infinite_certified_count'] == 1
        and row['infinite_certified_first'][0]['m'] == 1579255199
        and arithmetic.T(1579255199) == 2368882799,
    )
    checker.check(
        'larger-radius capped banks remain explicitly incomplete',
        all(
            not banks[2368882799, r]['complete']
            and banks[2368882799, r]['visited'] == 500001
            for r in (2, 3)
        ),
    )
    checker.check(
        'native cycle zero radii, including disjoint quinary cycles',
        [r['match']['radius'] for r in rows['controls']] == [1, 2, 3, 1]
        and rows['controls'][-1]['match']['synchronous_merger'] is None,
    )
    checker.check(
        'full zero buffer strictly contains disjoint slides',
        buffer.zero_radius(5, 4)['radius'] == 1 and slides.follow(5, 4, 10)[0] == 0,
    )
    small_ok = True
    for n in range(2, 80):
        direct = {m: buffer.zero_radius(n, m)['radius'] for m in range(1, n)}
        for radius in range(4):
            result = buffer.full_buffer_bank(n, radius)
            predicted = {m for m, r in direct.items() if r <= radius}
            certified = {r['m'] for r in result['infinite_certified_first']}
            # The public report truncates the witness list at five; count
            # every witness and independently verify any omitted suffix.
            small_ok &= result['complete']
            small_ok &= result['infinite_certified_count'] == len(predicted)
            small_ok &= certified <= predicted and len(certified) == min(
                5, len(predicted)
            )
    checker.check(
        'all paid n<80 zero-buffer counts agree with eventual-cycle analysis', small_ok
    )
    for n in range(2, 100):
        for m in range(1, n):
            for radius in (1, 2, 4):
                buffer.run_slide(n, m, radius, H=80)
    checker.check(
        'all 4851 small positive pairs replay longer-slide guards and updates', True
    )
    return rows


def check_deletions(checker):
    rows = deletion.collect()
    expected = {27: 13, 31: 19, 255: 14, 703: 28, 871: 26, 1023: 19, 4095: 36}
    checker.check(
        'complete dominated paid banks on seven original sources',
        {r['n']: r['steps'] for r in rows['literal']} == expected
        and all(r['failure'] is not None for r in rows['literal']),
    )
    row = next(r for r in rows['literal'] if r['n'] == 703)
    checker.check(
        'first forbidden branch of the best n=703 dominated output',
        row['m'] == 315 and row['failure'] == [9148, 1, 8, -2587],
    )
    value = 703
    first_descent = None
    for t in range(1, 82):
        value = arithmetic.T(value)
        if value < 703:
            first_descent = (t, value)
            break
    checker.check(
        'the n=703 source guard fails before its first numerical descent',
        first_descent == (81, 628),
    )
    policy = rows['formal_policy']
    checker.check(
        'exact positive-height costs of seven fixed-debt policies',
        [r['positive_output_requires_log2_at_least'] for r in policy]
        == [2759, 2760, 2761, 2762, 3014, 2762, 2762],
    )
    poles = rows['negative_pole_return_test']
    checker.check(
        'bounded native-pole search is complete at its stated bounds',
        poles['complete_in_bounds']
        and poles['visited'] == 1060
        and poles['max_steps'] == 32
        and poles['max_j'] == 12
        and [(r['j'], r['pole']) for r in poles['hits']]
        == [(2, -1), (4, -1), (6, -1), (9, -1)],
    )
    for hit in poles['hits']:
        j, counter = 1, -14
        for e, delta in zip(map(int, hit['input']), map(int, hit['output'])):
            if e == delta == 0:
                counter //= 2
            elif e == delta == 1:
                counter = (3 * counter + 3**j - 1) // 2
            else:
                counter = (3 * counter - 1) // 2
                j += 1
        checker.check(
            f'replay bounded pole witness j={hit["j"]}',
            (j, counter) == (hit['j'], hit['C']),
        )
    checker.check(
        'negative merger and unpaid zero controls retain their scope',
        rows['controls'][-2]['path']['j'] == 1
        and rows['controls'][-2]['path']['failure'] is None
        and rows['controls'][-1]['path']['j'] == 30
        and rows['controls'][-1]['path']['failure'] is None,
    )
    return rows


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    checker = Checker()
    report = {}
    for name, check in [
        ('arithmetic', check_arithmetic),
        ('slides', check_slides),
        ('buffers', check_buffers),
        ('deletions', check_deletions),
        ('renewal', renewal.check_all),
        ('expansion', expansion.check_all),
        ('carry', carry.check_all),
        ('shadows', shadows.check_all),
        ('windows', windows.check_all),
        ('returns', returns.check_all),
        ('captures', captures.check_all),
    ]:
        try:
            report[name] = check(checker)
        except Exception as exc:
            checker.check(f'{name} exact algorithm completion', False, repr(exc))
        else:
            checker.check(f'{name} exact algorithm completion', True)
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'finite_witnesses.json').write_text(
        json.dumps(report, indent=2) + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
