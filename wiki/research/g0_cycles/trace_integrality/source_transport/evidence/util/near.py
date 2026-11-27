"""Exact near-cell controls and tests with tied minimum layers.

Near-cell status is decided by integer powers.  Exact retained words are reconstructed as changed-forcing cycles.
No ordinary-source existence is inferred from them.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

from .averages import inspect as mixed_inspect
from .common import carry, literal, need, primitive
from .dyadic import power_sparse
from .families import inspect
from .residual import log_bracket
from .twisted import bases, decode, local_rule, min_weight_set, mul, phi_inverse

HERE = Path(__file__).resolve().parents[1] / 'output'


def near_control(row):
    K, A, d = row['K'], row['A'], row['d']
    e = tuple(row['e'])
    b = row['b']
    D = (1 << A) - 3**K
    E = gcd(D, carry(e, 3))
    need(len(e) == K and sum(e) == A and gcd(K, A) == d, 'near witness count cell')
    need(primitive(e), 'near witness has its stated primitive period')
    need(
        E == row['E'] and b == D // E, 'near witness full residual and minimal forcing'
    )
    need(
        2 ** (A * (K - 1)) < (1 << d) * 3 ** (K * (K - 1)),
        'exact generalized near-cell condition',
    )
    xs = literal(e, 3, b)
    need(xs is not None, 'near witness literal source')
    cs = Counter()
    rows = []
    inspect(e, 3, b, cs, rows)
    ms = Counter()
    mr = []
    mixed_inspect(e, 3, b, ms, mr)
    l2, _ = log_bracket(Fraction(1, 3))
    unitmin = Fraction(min(xs), b)
    unitmax = Fraction(max(xs), b)
    sufficient = unitmin * 3 * l2 > K * (K - 1)
    need(
        str(unitmin) == row['unitmin'] and str(unitmax) == row['unitmax'],
        'exact rational extrema',
    )
    need(
        sufficient == row['min_exceeds_near_sufficient_bound'],
        'rational minimum threshold',
    )
    need(sum(2 * x < max(xs) for x in xs) == row['q'], 'low-phase count')
    need(not rows and not mr, 'no image in the declared finite families')
    result = dict(row, stats=cs, rows=rows, mixed_stats=ms, mixed_rows=mr)
    print('Near-cell source', K, A, dict(cs), dict(ms), flush=True)
    return result


def tied_layers():
    K, A = 10, 16
    stats = Counter()
    witness = None
    for j, h, d in bases(K, A):
        a, den, phi = phi_inverse(K, d)
        for mask in range(1 << K):
            g = tuple(1 + ((mask >> i) & 1) for i in range(K))
            if not local_rule(g, d):
                continue
            f = mul(phi, g, d)
            need(power_sparse(f), 'local rule at tied layers')
            e, v = decode(f, A, j, h), decode(g, A, j, h)
            if e is None or v is None:
                continue
            stats['pairs'] += 1
            mf = min_weight_set(f, d)
            mg = min_weight_set(g, d)
            need(mf == mg, 'full tied minimum set preserved')
            stats['multiple_minima'] += len(mf[1]) > 1
            D = (1 << A) - 3**K
            b = D // gcd(D, carry(e, 3))
            xs = literal(e, 3, b)
            ys = literal(v, 3, b)
            need(ys is not None, 'denominator unit in this cell')
            need(max(ys) < max(xs), 'near-cell maximum at a common minimum layer')
            if witness is None and len(mf[1]) > 1:
                witness = dict(
                    e=e,
                    v=v,
                    j=j,
                    h=h,
                    d=d,
                    f=f,
                    g=g,
                    minimum=mf,
                    b=b,
                    source_max=max(xs),
                    target_max=max(ys),
                )
    print('TIED', dict(stats), witness, flush=True)
    return dict(stats=stats, witness=witness)


def main():
    inputs = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/near_sources.json').read_text()
    )
    controls = [near_control(row) for row in inputs]
    tied = tied_layers()
    (HERE / 'near.json').write_text(
        json.dumps(dict(controls=controls, tied=tied), indent=1) + '\n'
    )


if __name__ == '__main__':
    main()
