"""Exact low-degree mixed-relation defects; no Haar quadrature.

Every orbit example uses all time rows up to a complete block cut.  The two
explicit lacunary polynomials are analytic controls, not Collatz orbits.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import factorial
from pathlib import Path
import json

from .conditional import blocks, lattice


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def power_defect(terms, new_start, degree):
    """A term is (time, positive rational-character value), here integer."""
    lifted = Counter()
    for ix in combinations_with_replacement(range(len(terms)), degree):
        t, v, new = 0, 1, 0
        mult = factorial(degree)
        for multiplicity in Counter(ix).values():
            mult //= factorial(multiplicity)
        for i in ix:
            t += terms[i][0]
            v *= terms[i][1]
            new += i >= new_start
        lifted[t, v, new] += mult
    actual, tags = Counter(), defaultdict(list)
    for (t, v, k), value in lifted.items():
        actual[t, v] += value
        tags[t, v].append((k, value))
    ma = sum(v * v for v in actual.values())
    mf = sum(v * v for v in lifted.values())
    require(ma >= mf, 'free marking can only split positive coefficients')
    bad = [(key, data) for key, data in tags.items() if len(data) > 1]
    witness = None
    if bad:
        key, data = min(bad)
        want = {k for k, _ in data}
        representative = {}
        for ix in combinations_with_replacement(range(len(terms)), degree):
            t, v, new = 0, 1, 0
            for i in ix:
                t += terms[i][0]
                v *= terms[i][1]
                new += i >= new_start
            if (t, v) == key and new in want and new not in representative:
                representative[new] = [terms[i] for i in ix]
                if len(representative) == len(want):
                    break
        witness = dict(time_product_key=key, multiplicities=data,
                       representative=representative)
    return dict(degree=degree, actual_moment=ma, free_moment=mf,
                defect=ma - mf, mixed_keys=len(bad), witness=witness)


def orbit(n, a, c, times):
    bs = blocks(n, a, c, 52)
    _, _, orders = lattice(bs, a)
    rows = []
    for block, order in zip(bs[1:], orders):
        t, v, length = block
        if t not in times:
            continue
        x, terms = n, []
        for i in range(t + length):
            terms.append((i, (a - 2) * x + c))
            x = (a * x + c) // 2 if x % 2 else x // 2
        require(terms[t][1] == v, 'actual block head')
        moments = [power_defect(terms, t, k) for k in (2, 3)]
        for moment in moments:
            if order['m'] is None or order['m'] > moment['degree']:
                require(moment['defect'] == 0, 'fibre order forces moment vanishing')
        row = dict(n=n, a=a, c=c, start=t, cut=t + length,
                   fibre_order=order['m'], moments=moments)
        rows.append(row)
        print(n, a, c, t, t + length, order['m'],
              [r['defect'] for r in moments], flush=True)
    require(len(rows) == len(times), 'every requested complete block found')
    return rows


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    rows = orbit(27, 3, 1, {54, 56, 59, 63, 64, 65, 66, 68, 70, 80, 94})
    rows += orbit(1, 3, 1, {4, 6, 12, 24})
    rows += orbit(5, 3, -1, {6, 9, 18})
    rows += orbit(13, 5, 1, {11, 12, 13, 14, 20})
    controls = []
    for exponent in (2, 3):
        terms = [(0, 1), (1, 1), (exponent, 1)]
        controls.append(dict(polynomial=f'1+z+z^{exponent}',
                             actual_orbit=False,
                             moments=[power_defect(terms, 2, k) for k in (1, 2, 3)]))
    (Path(__file__).resolve().parents[1] / 'output' / 'relation_moments.json').write_text(json.dumps(
        dict(orbit_rows=rows, analytic_controls=controls), indent=2) + '\n')

    return dict(orbit_rows=rows, analytic_controls=controls)


if __name__ == '__main__':
    main()
