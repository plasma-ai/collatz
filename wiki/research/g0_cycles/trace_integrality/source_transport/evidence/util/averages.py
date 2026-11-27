"""Test two distinct positive binomial factors.

This tests all unordered products of two distinct monomials at the same
full-dimensional basis.  It also checks all retained controls.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path

from .common import canon, carry, comps, controls as control_rows, primitive
from .families import hit, operators, twoadic
from .twisted import bases, form, mul

HERE = Path(__file__).resolve().parents[1] / 'output'


def inspect(e, m, b, stats, rows):
    K = len(e)
    A = sum(e)
    j, h, d = bases(K, A)[0]
    f, _ = form(e, j, h)
    ops = operators(K, d)
    success = False
    for left, right in combinations(ops, 2):
        r, t, u, _, _, a = left
        s, v, w, _, _, bb = right
        pol = mul(a, bb, d)
        nums = mul(pol, f, d)
        stats['products'] += 1
        q = nums[0] >> twoadic(nums[0])
        if not all((x >> twoadic(x)) == q for x in nums):
            continue
        success |= hit(
            e,
            m,
            b,
            j,
            h,
            d,
            pol,
            q,
            'positive',
            dict(left=(r, t, u), right=(s, v, w)),
            stats,
            rows,
        )
    stats['sources_with_mixed'] += success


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
    controls = []
    for src in control_rows():
        cs = Counter()
        cr = []
        inspect(tuple(src['source']), src['m'], src['b'], cs, cr)
        controls.append(
            dict(m=src['m'], b=src['b'], K=len(src['source']), stats=cs, rows=cr)
        )
        print('CONTROL', src['m'], src['b'], dict(cs), flush=True)
    old = json.loads((HERE / 'families.json').read_text())
    old_sources = {
        tuple(x['e']) for x in old['rows'] if x['kind'] == 'positive' and x['unit']
    }
    new_sources = {tuple(x['e']) for x in rows if x['unit']} - old_sources
    stats['sources_new_to_single_positive'] = len(new_sources)
    (HERE / 'averages.json').write_text(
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
