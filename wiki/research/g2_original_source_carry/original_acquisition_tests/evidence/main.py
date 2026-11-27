"""Replay finite block and original-acquisition tests with exact arithmetic.

Check five rational cycles, forty guarded first blocks, fixed grouping,
five originally paid positive pairs, six native control cycles, sixteen
guarded inverse constructions, sixty-eight graph pullbacks, the complete
specified length-32 guard census, and the bounded interrupted-chain policy.
All inputs are constants or deterministic words in the retained modules.
The only external code dependency is the public L4686 evidence helper;
Python integers, fractions and tools.Checker supply the arithmetic/checks.
No private inputs, network, discovery output or quick mode. Expected runtime
under one minute. Finite results do not prove divergence, H2, termination of
an unbounded policy, or coverage beyond the stated finite family.
From the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/original_acquisition_tests/evidence/main.py
"""
from fractions import Fraction as F

from tools import Checker, evidence_parser

import graph_pullback
import greedy_inverse
import guard_census
import inverse_bursts
import lambda_blocks
from common import N, P


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    data = lambda_blocks.run()
    expected_cycles = [
        ('-1/27', '100101', '10'),
        ('0', '', '0'),
        ('979/729', '11010011011100', '01'),
        ('652/729', '0011011100001', '10'),
        ('361214/1594323', '0100011101011001101111100100', '01'),
    ]
    c.check('five exact reference cycle certificates',
            [(r['q'], r['prefix'], r['cycle'])
             for r in data['reference_cycles']] == expected_cycles)
    for row in data['models']:
        c.check(f"guarded first blocks for {row['model']}",
                len(row['first_blocks']) == 8 and
                all(F(r['product']) < 1 for r in row['first_blocks']))
        c.check(f"fixed grouping for {row['model']}",
                [r['blocks'] for r in row['groups']] == [2, 4, 8] and
                all(F(r['product']) < 1 for r in row['groups']))
    c.check('same paid three-divisible originals and their full input depths',
            [(r['n_bits'], r['full_input_D']) for r in data['originals']]
            == [(1160, 12)] + [(647, 6)] * 4 and
            all(r['three_divisible'] for r in data['originals']))
    c.check('native signed and quinary cycles',
            [r['word'] for r in data['controls']] ==
            ['1', '110', '11110111000', '11000', '1110000', '1100100'] and
            all(r['repeat'] == r['start'] for r in data['controls']))
    c.check('unchanged original binary cylinder',
            N == 4782099759566137678256777327 and P == 1 << 94)
    bursts = inverse_bursts.run()
    c.check('sixteen retained guarded inverse constructions',
            len(bursts) == 16 and all(F(r['bound']) < 1 for r in bursts))
    c.check('guarded constructions include three-divisible originals',
            any(r['proofs'][0]['input_mod3'] == 0 for r in bursts))
    pulls = graph_pullback.run()
    c.check('sixty-eight fixed-original graph pullbacks', len(pulls) == 68)
    c.check('retained twenty-eight-letter acquisition is L4693', any(
        r['p'] == 631 and r['h'] == 4 and
        r['source_word'] == '1111110101010011011111100110' and
        324*int(r['m0']) == 631*int(r['n0'])+35 and
        324*int(r['mstep']) == 631*int(r['nstep'])
        for r in pulls))
    census = guard_census.run()
    c.check('exact finite guard census by graph', [
        (r['p'], r['H'], r['successful_guard_count'],
         r['antichain_count'], r['measure']) for r in census['summary']
    ] == [(13, 15, 7, 6, '8/59049'), (15, 16, 1, 1, '1/6561'),
          (631, 15, 186, 128, '2146/59049'),
          (835, 15, 99, 71, '305/59049')])
    c.check('guard depths and exact payment bounds in the finite family',
            all(r['h'] >= 4 and F(r['ratio_bound']) < 1
                for r in census['rows']))
    c.check('union of disjoint noncontained guards',
            len(census['union_guards']) == 200 and
            census['union_measure'] == '2456/59049' and
            F(census['union_measure']) < F(2, 3))
    greedy = greedy_inverse.run()
    c.check('bounded interrupted-chain policy has no success in its scope',
            len(greedy) == 16 and all(
                not r['uniform']['found'] and len(r['pointwise']) == 7 and
                all(not t['found'] for t in r['pointwise']) for r in greedy))
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
