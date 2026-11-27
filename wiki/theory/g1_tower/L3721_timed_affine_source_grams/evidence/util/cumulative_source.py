"""Two exact balances in one fixed final space: returns and specialization."""

from fractions import Fraction as Q
import json
from pathlib import Path
import sys
import time

from center_profiles import (
    orbit,
    lifted,
    evaluate,
    gram,
    minimum,
    quadratic,
    require,
    encode,
)


def difference(A, B):
    return [[a - b for a, b in zip(ar, br)] for ar, br in zip(A, B)]


def transport(oldG, newG, oldh, newh, oldE, newE):
    cost = quadratic(difference(newG, oldG), oldh)
    displacement = [b - a for a, b in zip(oldh, newh)]
    saving = quadratic(newG, displacement)
    require(newE == oldE + cost - saving, 'full fixed-space prefix transport')
    return cost, saving


def work(n, N):
    start = time.monotonic()
    xs = orbit(n, N)
    lab = lifted(xs)
    allF = {(t, *label): 1 for t, label in enumerate(lab)}
    pp = [{(0, 0, 0): 1}] + [
        {(j - t, AA - A, BB - B): 1 for j, (AA, BB) in enumerate(lab) if j > t}
        for t, (A, B) in enumerate(lab[:-1])
    ]
    qq = [evaluate(p, n) for p in pp]
    cuts = [0] + [t + 1 for t in range(1, N) if xs[t] % 2 and not xs[t - 1] % 2]
    if cuts[-1] != N:
        cuts.append(N)
    rows = []
    oldG0, _ = gram({}, pp)
    oldG1, _ = gram({}, qq)
    oldE0, oldh0 = minimum(oldG0)
    oldE1, oldh1 = minimum(oldG1)
    require(oldE0 == oldE1 == 1, 'zero source-cut normalization')
    previous_source_gain = Q(0)
    for K in cuts[1:]:
        F = {k: v for k, v in allF.items() if k[0] < K}
        G0, _ = gram(F, pp)
        G1, _ = gram(evaluate(F, n), qq)
        E0, h0 = minimum(G0)
        E1, h1 = minimum(G1)
        cost0, save0 = transport(oldG0, G0, oldh0, h0, oldE0, E0)
        cost1, save1 = transport(oldG1, G1, oldh1, h1, oldE1, E1)
        source_cost = quadratic(difference(G1, G0), h0)
        source_save = quadratic(G1, [b - a for a, b in zip(h0, h1)])
        require(
            E1 == E0 + source_cost - source_save, 'source specialization at same cut'
        )
        source_gain = E0 - E1
        mixed_increment = (cost0 - cost1) - (save0 - save1)
        require(
            source_gain - previous_source_gain == mixed_increment,
            'complete mixed return/source increment',
        )
        row = {
            'cut': K,
            'actual_energy': E1,
            'reference_energy': E0,
            'actual_return_cost': cost1,
            'actual_return_saving': save1,
            'reference_return_cost': cost0,
            'reference_return_saving': save0,
            'source_cost': source_cost,
            'source_saving': source_save,
            'cumulative_source_gain': source_gain,
            'new_source_gain': source_gain - previous_source_gain,
        }
        rows.append(row)
        oldG0, oldG1, oldE0, oldE1, oldh0, oldh1 = G0, G1, E0, E1, h0, h1
        previous_source_gain = source_gain
    require(
        rows[-1]['actual_energy']
        == 1 + sum(r['actual_return_cost'] - r['actual_return_saving'] for r in rows),
        'complete cumulative source cost',
    )
    return {
        'n': n,
        'N': N,
        'states': xs,
        'fixed_center_dimensions': N - 1,
        'rows': rows,
        'seconds': time.monotonic() - start,
    }
