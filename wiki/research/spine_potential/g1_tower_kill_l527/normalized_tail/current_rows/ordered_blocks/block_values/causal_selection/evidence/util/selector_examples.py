"""Exact first-witness counterexample, retaining the entire source window."""
from optimizer import Q, anchors, best
from common import check


def run():
    seed = 183
    rows = anchors(seed)
    old = best(rows, 4, seed + 1)
    new = best(rows, 6, seed + 1)
    check((rows[4]['t'], rows[4]['d']) == (16, 3), 'old first-witness anchor')
    check((rows[6]['t'], rows[6]['d']) == (23, 6), 'first qualifying witness')
    clearance = 3*rows[6]['d']-2*(rows[6]['t']-rows[4]['t']-rows[4]['d'])
    check(clearance == 10, 'first-witness exact clearance')
    check(3*rows[5]['d']-2*(rows[5]['t']-rows[4]['t']-rows[4]['d']) <= 9,
          'no earlier qualifying witness')
    check(old['E'] == 19 and new['E'] == 29, 'first-witness causal precisions')
    check(old['r'] == Q(50171967, 104995079), 'old complete first-witness ratio')
    check(new['r'] == Q(36575363943, 76598816090), 'new complete first-witness ratio')
    check(new['r']/old['r'] == Q(76541412591, 76598816090) < 1,
          'first-witness gain is false')
    return dict(seed=seed, old_ratio=str(old['r']), new_ratio=str(new['r']))
