"""Non-singleton repair: zero mass separately on both branches.

This removes the freely growing group-mass parameter and retains complete
original-source coefficients. The cases are finite convergent controls.
"""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from util.cosets import image


def measure(F, z0):
    g = gcd(*F)
    F = [x // g for x in F]
    value = F[0] * z0 + F[1]
    if value == 0:
        return dict(primitive=F, content=g, zero=True)
    return dict(
        primitive=F,
        content=g,
        zero=False,
        value=value,
        precision=v2(value),
        Q=str(Fraction(2 ** v2(value), sum(map(abs, F)))),
    )


def run(record):
    z0 = record['seed']
    ts = record['cuts']
    k = record['first_split']
    hist = history(z0)
    vals = [hist[0][t + k] for t in ts]
    even = [i for i, x in enumerate(vals) if x % 2 == 0]
    odd = [i for i, x in enumerate(vals) if x % 2]
    i, j = even
    a, b = odd
    de = vals[i] - vals[j]
    do = vals[a] - vals[b]
    g = gcd(de, do)
    c = [0] * 4
    c[i] = do // g
    c[j] = -do // g
    c[a] = -de // g
    c[b] = de // g
    require(
        sum(c) == sum((c[ii] * vals[ii] for ii in range(4))) == 0,
        'branch_balance: sum(c) == sum((c[ii] * vals[ii] for ii in range(4))) == 0',
    )
    require(
        sum((c[ii] for ii in even)) == sum((c[ii] for ii in odd)) == 0,
        'branch_balance: sum((c[ii] for ii in even)) == sum((c[ii] for ii in odd)) == 0',
    )
    initial = image(hist, ts, c, 0)
    require(
        initial[0] * z0 + initial[1] == 0,
        'branch_balance: initial[0] * z0 + initial[1] == 0',
    )
    split = image(hist, ts, c, k + 1)
    S = sum(c[ii] * hist[0][ts[ii] + k + 1] for ii in range(4))
    require(S == de * do // g, 'branch_balance: S == de * do // g')
    require(
        v2(S) == max(v2(de), v2(do)), 'branch_balance: v2(S) == max(v2(de), v2(do))'
    )
    pair = []
    for uu, vv in (even, odd):
        cc = [0] * 4
        cc[uu] = 1
        cc[vv] = -1
        pair.append(measure(image(hist, ts, cc, k), z0))
    M = measure(split, z0)
    ratio = Fraction(M['Q']) / max(Fraction(x['Q']) for x in pair)
    return dict(
        seed=z0,
        cuts=ts,
        split=k,
        values=vals,
        coefficients=c,
        initial_multiplier=initial[0],
        genuine=bool(initial[0]),
        differences=[de, do],
        difference_gcd=g,
        raw_evaluation=S,
        split_form=M,
        pair_forms=pair,
        ratio_to_best_pair=str(ratio),
    )


if __name__ == '__main__':
    source = json.loads(Path(sys.argv[2]).read_text())
    rows = [run(r) for r in source['splits'] if len(r['cuts']) == 4]
    Path(sys.argv[3]).write_text(json.dumps(rows, indent=2))
    for r in rows:
        print(
            r['seed'],
            r['cuts'],
            'c',
            r['coefficients'],
            'genuine',
            r['genuine'],
            'v2S',
            v2(r['raw_evaluation']),
            'Q',
            r['split_form']['Q'],
            'pair improvement',
            r['ratio_to_best_pair'],
        )
