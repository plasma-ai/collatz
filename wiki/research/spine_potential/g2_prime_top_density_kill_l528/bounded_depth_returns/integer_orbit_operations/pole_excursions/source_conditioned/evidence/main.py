"""Exact source-conditioned selection evidence; finite scope only.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/evidence/main.py

Integer and Fraction arithmetic. Required inputs are the retained carry cover
and assets/paid_chain_word.json. Every output is regenerated before consumption.
Checks the formal recursion's finite prefixes, five ordinary bad future guards,
the 31-cut paid ordinary chain, cycle payments and their bad futures, the
103-guard repair, two phase edges, and bounded inverse/negative-return searches.
No infinite ordinary realization, arbitrary-source coverage, or L528 is proved
by these computations. The all-parameter arguments are in the claim proofs.
Full default run; allow a few minutes and less than 2 GiB. No quick mode.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser
from util import (
    cycle_payment,
    formal_guards,
    future_guard,
    negative_returns,
    odd_guard,
    paid_chain,
    phase_change,
    phase_graph,
    translated_inverse,
)
from util.arithmetic import CHECKER, data, need

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def check_anchor_certificates():
    pre = phase_change.prefix_word()
    q, count, carry = data(pre)
    need((q, count, carry) == (36, 23, 160147658827), 'exact original prefix data')
    p0, mu = F(3**23, 2**36), F(2187, 2048)
    need(F(carry, 2**36)+17 == p0*F(30859, 2187),
         'exact shifted original prefix identity')
    entry, loop = phase_graph.match(2, -91, 65), phase_graph.match(5, -41, 23)
    for row, oi in ((entry, 40), (loop, 17)):
        length, count, carry = data(row['input'])
        need(count == oi, 'phase word input weight')
        need((carry+17*(2**length-3**count)) % 103 == 0,
             'phase word preserves the actual odd-prime guard')
        need(phase_graph.minimum_multiplier(row['input'])
             == (F(3**count, 2**length), F(3**count, 2**length)),
             'minimum phase prefix multiplier is at its endpoint')
    need(phase_graph.minimum_multiplier(pre)[0] == 1 and
         phase_graph.minimum_multiplier(cycle_payment.U)[0] == 1,
         'prefix and common cycle pay all their internal prefixes')
    need(p0*mu**65*F(3**40,2**70) >= 1 and mu**12*F(3**17,2**28) > 1,
         'exact entry and return padding pays all prefixes')
    a0 = F(9,206)*p0
    need(F(1,32) < a0 < F(3,50) and -17 < a0*F(30859,2187)-17 < 0,
         'positive strictly smaller original source on twelve-one guard')
    need((-30859*pow(2187,-1,103)) % 103 == 6, 'original odd-prime residue')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    check_anchor_certificates()

    formal_guards.main()
    guards = read('formal_guards')
    need(len(guards['block_checks']) == 102, '102 canonical parameter tests')
    need(guards['finite_envelope_recursion']['length'] == 46439,
         'specified 64-block recursion length')
    need([r['output_envelope'] for r in guards['ordinary_guard_fixtures']]
         == [22, 202, 562, 1282, 2722], 'complete bad future envelopes')

    paid_chain.main()
    paid = read('paid_chain')
    need(len(paid['input_word']) == 60951, 'retained finite chain length')
    need(paid['input_trajectory']['reached_one'] and
         paid['input_trajectory']['steps'] == 363711, 'finite input convergence time')
    for row in paid['outputs']:
        need(len(row['rows']) == 31, 'all thirty-one prescribed cuts checked')
        need(row['output_trajectory']['reached_one'] and
             row['output_trajectory']['steps'] == (294532 if row['p'] == 9 else 359781),
             'finite companion convergence time')
        need(max(r['output_envelope'] for r in row['rows'])
             == (18 if row['p'] == 9 else 3946), 'complete companion depth range')
        if row['p'] == 9:
            need(min(r['output_bits'] for r in row['rows']) >= 49050,
                 'paid cuts precede small terminal values')

    cycle_payment.main()
    cycles = read('cycle_payment')
    need(sum(len(f['new_inverse_sources']) for f in cycles['fixtures']) == 120,
         'all 120 inverse-payment cuts')
    for f, expected in zip(cycles['fixtures'], [261, 525, 1053, 2109]):
        for row in f['old_originals']:
            need(row['rows'][0]['full_envelope'] == expected,
                 'simultaneous original-pole failure')
            need(row['rows'][0]['cap_9_10'], 'old original cap still paid')
        for row in f['new_inverse_sources']:
            need(row['eligible_pd'] and row['full_output_envelope'] <= 4,
                 'passing full-depth inverse-payment fixture')

    future_guard.main()
    guards = read('future_guard')
    need([row['full_output_envelope'] for row in guards] == [139, 283, 571, 1147],
         'bad full futures after cheap inverse payment')

    translated_inverse.main()
    translated = read('translated_inverse')
    need([row['accepted'] for row in translated] == [True, True, True, False],
         'finite inverse search joint budget outcomes')
    need(all(row['inverse_multiplier'] == '3/2' and
             row['full_output_envelope'] == 6 for row in translated),
         'length-32 exhaustive inverse and full future results')

    phase_change.main()
    phase = read('phase_change')
    need(F(phase['pole_minimum_multiplier']) == F(3**18,2**32),
         'exact minimum multiplier on the bad preperiod and cycle')
    need(all(row['output_full_depth'] == 12 for row in phase['finite_repair']),
         'phase-changing map repairs the four specified fixtures')
    need([min(row['output_full_D'] for row in f['rows'])
          for f in phase['failed_guard_fixtures']] == [204, 1260, 3372],
         'phase-changing map paid bad futures')
    need([row['U_anchor_residual'] for row in phase['controls']]
         == ['0', '-2363/1024', '-633343/1024'], 'U control residuals')
    need([row['V_anchor_residual'] for row in phase['controls']]
         == ['0', '-5/2', '-39/2'], 'V control residuals')
    need([row['Z_anchor_residual'] for row in phase['controls']]
         == ['0', '-3475/1024', '-936703/1024'], 'Z control residuals')

    odd_guard.main()
    guarded = read('odd_guard')
    for f in guarded['fixtures']:
        need(int(f['source']) % 103 == 6, 'original-source odd-prime guard')
        need(len(f['rows']) == 40, 'forty cuts on one original guarded source')
        need(all(row['full_output_D'] <= 12 for row in f['rows']),
             'odd-prime repair complete future depths')

    phase_graph.main()
    graph = read('phase_graph')
    need(graph['entry_padding'] == 65 and graph['loop_padding'] == 12,
         'explicit original input payment padding')
    need(len(graph['recurrent_cuts']) == 9, 'all nine recurrent endpoints')
    need(all(row['output_D'] <= 12 for row in graph['recurrent_cuts']),
         'complete output envelopes on the ordinary graph witness')
    need(all(row['input_pd'] and row['input_depth'] == 4
             for row in graph['recurrent_cuts'][:-1]),
         'first eight recurrent input cuts are globally shallow pd')
    need(graph['recurrent_cuts'][-1]['input_D'] == 15,
         'last cut includes the deliberate terminal guard')
    need(graph['input_trajectory']['reached_one'] and
         graph['output_trajectory']['reached_one'], 'graph fixture is convergent')
    need(graph['uncovered_guarded_state']['input_full_D'] == 3,
         'shallow integral state outside the two-token grammar')
    need(int(graph['original_source']) % 103 == 6,
         'same original source satisfies the odd-prime guard')

    negative_returns.main()
    negative = read('negative_returns')
    counts = {int(k): v for k, v in negative['charge_difference_counts'].items()}
    need(negative['witnesses'] == [] and sum(counts.values()) == 12266,
         'bounded negative-prehistory return census')
    need(min(counts) == -3 and max(counts) == 24,
         'bounded census charge range')

    print('All retained finite selection and arithmetic supplier checks passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
