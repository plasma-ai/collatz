"""Exact joint-clock and closed-source identity checks.

Default and --quick run the same complete retained tests: 11891 cylinder
comparisons, the J<=64/L<=8 head domain, 27021 nonzero formal neighbor
cases, 4088 residue classes, 18 local windows with three lifts each,
three height families with inverse lengths 0/1/5/20/100, finite reference
defects, 106 closed positive rational controls and two exact counterexamples.
Python integers and fractions only. Usually under a few minutes, below
the 4 GiB research allowance. No convergence or uniform exclusion follows
from these tests. No cached results or private files are read.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/main.py
"""

from fractions import Fraction
from pathlib import Path
import random
import runpy
import sys

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    here = Path(__file__).resolve().parent
    util = here / 'util'
    sys.path.insert(0, str(util))

    def leg(name):
        return runpy.run_path(str(util / name), run_name='__main__')

    cylinders = leg('cylinders.py')
    checker.check('exact cylinder interval, strips, changed maps and literal controls',
                  cylinders['count'] == 11891 and cylinders['events'] == 3)
    heads = leg('head_tail.py')
    checker.check('all head candidates J<=64, L<=8 with unrestricted forced tail',
                  len(heads['rows']) == 8 and not any(r['events'] for r in heads['rows'])
                  and heads['carry_checks'] == 5270 and heads['reset_checks'] == 623)
    neighbors = leg('neighbors.py')
    checker.check('lost-high witness, formal neighbor formulas and residue periods',
                  neighbors['formal'] == 27021 and neighbors['zero_terminal'] == 6
                  and neighbors['residue_checks'] == 4088)

    from cone import v2

    for J, L, b, eta, bound in [(5, 6, 5, 14, 11), (473, 4, 5, 16, 15)]:
        H = J + L
        Q = ((1 << L) - b) * 3**J + (1 << H) - 1
        checker.check(f'scalar head ceiling counterexample J={J}, L={L}',
                      v2(Q) == eta > bound == L + J.bit_length() + 2
                      and 0 < 3*b <= (1 << L)-1)

    lifts = leg('local_lifts.py')
    checker.check('18 exact windows, three ordinary lifts each',
                  len(lifts['rows']) == 18
                  and all(len(r['pairs']) == 3 and r['mu_lt_one'] and r['fix_lt_one']
                          for r in lifts['rows']))
    inverse = leg('inverse.py')
    checker.check('three explicit height families and arbitrary-history first tests',
                  [r['H'] for r in inverse['rows']] == [31, 340, 354357]
                  and all([c['inverse_length'] for c in r['cases']] == [0, 1, 5, 20, 100]
                          for r in inverse['rows']))
    refs = leg('references.py')
    checker.check('retained reference defect and same-mean counterfamilies',
                  list(refs['first'].values()) == [1, 1, 3, 1, 1, 1, 3, 1, 1, 2]
                  and len(refs['rows']) == 384)

    build = leg('units.py')['build']
    rng = random.Random(74291)
    counts = {}
    for p, f in [(3, 1), (3, -1), (5, 1)]:
        count = 0
        for _ in range(60):
            H = rng.choice([1, 2, 3, 4, 7])
            r = rng.choice([1, 3, 5])
            blocks = [[rng.choice([1, 1, 2, 3]) for _ in range(rng.randrange(8))]
                      + [H + rng.randrange(1, 5)] for _ in range(r)]
            if build(H, blocks, p, f) is not None:
                count += 1
        counts[p, f] = count
    for H, blocks, p, f in [(1, [[1, 1, 1, 2]], 3, -1), (1, [[4]], 5, 1)]:
        checker.check(f'explicit positive changed-map pair p={p}, f={f}',
                      build(H, blocks, p, f) is not None)
        counts[p, f] += 1
    checker.check('106 closed positive rational pairs, full kernel and grid transport',
                  counts == {(3, 1): 60, (3, -1): 1, (5, 1): 45})

    pointwise = build(3, [[1]*19 + [14], [4], [4]])
    if pointwise is None:
        raise ArithmeticError('missing positive pointwise-contraction control')
    checker.check('pointwise contraction fails outside the actual difference grid',
                  pointwise['coefficients'] == [Fraction(10460353203, 137438953472),
                                               Fraction(10460353203, 256),
                                               Fraction(9, 137438953472)]
                  and max(pointwise['coefficients']) > 1
                  and {v['W'].denominator for v in pointwise['vertices']} == {2230404315161})
    minimum = build(1, [[1, 1, 1, 2]]*4 + [[2]]*13)
    if minimum is None:
        raise ArithmeticError('missing positive minimum-unit control')
    us = [v['u'] for v in minimum['vertices']]
    checker.check('minimum-unit ceiling fails on a closed rational pattern',
                  min(us) == Fraction(343436469931192651088296457,
                                      241631459895276264674893207) > 1
                  and max(us) == Fraction(113700441382353270180050530801,
                                          241631459895276264674893207)
                  and all(u.denominator > 1 for u in us)
                  and minimum['vertices'][0]['W'].denominator == 138999121542547)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
