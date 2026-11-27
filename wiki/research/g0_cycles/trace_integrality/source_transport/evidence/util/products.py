"""Two signed inverse factors, allowing nonsparse intermediate vectors.

The exact trace and rank comparison are retained.  The one-factor near
bound is not assumed to apply to products.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path

from .common import (
    canon,
    carry,
    comps,
    controls as control_rows,
    literal,
    need,
    primitive,
    rank,
)
from .dyadic import power_sparse
from .families import operators, twoadic
from .quotients import reduced
from .twisted import bases, decode, form, mul, trace

HERE = Path(__file__).resolve().parents[1] / 'output'


def inspect(e, m, b, stats, rows):
    K = len(e)
    A = sum(e)
    D = (1 << A) - m**K
    E = abs(D) // gcd(abs(D), abs(b))
    j, h, d = bases(K, A)[0]
    f, _ = form(e, j, h)
    ops = operators(K, d)
    anyhit = False
    for left, right in combinations_with_replacement(ops, 2):
        r, t, u, a, ad, _ = left
        s, v, w, bb, bd, _ = right
        num, den = reduced(mul(a, bb, d), ad * bd)
        product = mul(num, f, d)
        stats['products'] += 1
        odd = den >> twoadic(den)
        if any(x % odd for x in product):
            continue
        g = tuple(x // odd for x in product)
        if not power_sparse(g):
            continue
        stats['sparse'] += 1
        target = decode(g, A, j, h)
        if target is None:
            continue
        stats['word'] += 1
        c, xs, ys = trace(e, target, j, h, d, num, odd, g, m, b)
        integral = all(x.denominator == 1 for x in ys)
        unit = gcd(den, E) == 1
        full = gcd(den, abs(D)) == 1
        need(not unit or integral, 'full prime-power double-product transfer')
        if integral:
            need(literal(target, m, b) == ys, 'every literal double-product row')
        lower = max(ys) < max(xs)
        stats['integral'] += integral
        stats['unit_lower'] += unit and lower
        if integral and lower and primitive(e):
            need(
                rank(target, ys) < rank(e, xs), 'double-product original rank decrease'
            )
        stats['higher'] += not lower
        stats['full_D_unit_lower'] += full and lower
        anyhit |= unit and lower
        rows.append(
            dict(
                e=e,
                v=target,
                K=K,
                A=A,
                j=j,
                h=h,
                d=d,
                m=m,
                b=b,
                E=E,
                factors=((r, t, u), (s, v, w)),
                den=den,
                unit=unit,
                full_D_unit=full,
                integral=integral,
                lower=lower,
                source_max=str(max(xs)),
                target_max=str(max(ys)),
                amplitudes=[str(x) for x in c],
            )
        )
    stats['sources_with_double'] += anyhit


def main():
    stats = Counter()
    rows = []
    for K in range(2, 10):
        for A in range((3**K).bit_length(), 2 * K):
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                D = (1 << A) - 3**K
                b = D // gcd(D, carry(e, 3))
                stats['sources'] += 1
                inspect(e, 3, b, stats, rows)
        print(K, dict(stats), flush=True)
    old = json.loads((HERE / 'families.json').read_text())
    old_sources = {
        tuple(x['e'])
        for x in old['rows']
        if x['kind'] == 'cyclo' and x['unit'] and x['lower']
    }
    new_sources = {
        tuple(x['e']) for x in rows if x['unit'] and x['lower']
    } - old_sources
    stats['sources_new_to_single_cyclo'] = len(new_sources)
    controls = []
    sources = control_rows()
    sources += [
        dict(source=c['e'], m=3, b=c['b'])
        for c in json.loads((HERE / 'near.json').read_text())['controls']
        if c['K'] <= 41
    ]
    for src in sources:
        cs = Counter()
        cr = []
        inspect(tuple(src['source']), src['m'], src['b'], cs, cr)
        controls.append(
            dict(m=src['m'], b=src['b'], K=len(src['source']), stats=cs, rows=cr)
        )
        print('CONTROL', src['m'], src['b'], len(src['source']), dict(cs), flush=True)
    (HERE / 'products.json').write_text(
        json.dumps(
            dict(
                stats=stats,
                rows=rows,
                controls=controls,
                new_sources=sorted(new_sources),
            ),
            indent=1,
        )
        + '\n'
    )
    print('FINAL', dict(stats), flush=True)


if __name__ == '__main__':
    main()
