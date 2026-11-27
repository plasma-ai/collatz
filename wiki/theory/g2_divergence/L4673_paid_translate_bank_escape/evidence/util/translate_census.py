"""Bounded original-translate census, using shared exact rational orbits."""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from core import d, seed, depthword, Jless
from periodic_tails import PREFIX, cycle_source
from families import inverse_word


def census(period, ks, limit=12000):
    p = depthword([(j, 1) for j in PREFIX])
    w = depthword([(j, 1) for j in period])
    ns = inverse_word(cycle_source(w), p)
    base = F(43, 64) * (ns + 1) - F(5, 4) - 1
    den = base.denominator
    cache, cycles = ({}, [])
    assignments, unresolved = ({}, [])
    for k in ks:
        v = base.numerator + k * den
        path, seen = ([], {})
        for _ in range(limit):
            if v in cache:
                cid = cache[v]
                break
            if v in seen:
                ring = path[seen[v] :]
                for j, n in enumerate(ring):
                    nxt = (3 * n + den) // 2 if n % 2 else n // 2
                    require(
                        nxt == ring[(j + 1) % len(ring)], 'translate_census: check 34'
                    )
                cid = len(cycles)
                cycles.append(
                    dict(
                        values=[str(F(n, den)) for n in ring],
                        bits=''.join((str(n % 2) for n in ring)),
                        negative=max(ring) < 0,
                        rho=str(F(sum((n % 2 for n in ring)), len(ring))),
                    )
                )
                break
            seen[v] = len(path)
            path.append(v)
            v = (3 * v + den) // 2 if v % 2 else v // 2
        else:
            unresolved.append(k)
            continue
        for v in path:
            cache[v] = cid
        assignments[str(k)] = cid
    good = [int(k) for k, cid in assignments.items() if cycles[cid]['negative']]
    nonzero = [
        k
        for k in good
        if any((F(v) + 1 != 0 for v in cycles[assignments[str(k)]]['values']))
    ]
    print(
        period,
        'states',
        len(cache),
        'cycles',
        len(cycles),
        'negative',
        len(good),
        'nonzero',
        len(nonzero),
        'unresolved',
        len(unresolved),
        'nearest',
        sorted(nonzero, key=abs)[:10],
        flush=True,
    )
    return dict(
        period=period,
        nstar=str(ns),
        cycles=cycles,
        assignments=assignments,
        negative=good,
        nonzero_negative=nonzero,
        unresolved=unresolved,
    )


def main():
    p = depthword([(j, 1) for j in PREFIX])
    n = seed(p)
    y = int(F(43, 64) * (n + 1) - F(5, 4) - 1)
    ks = [k for k in range(-8192, 8193) if (y + k + 1) % 16 == 0]
    for k in ks:
        require(
            0 < y + k < n and Jless(y + k, n) and (d(y + k) >= 4),
            'translate_census: check 64',
        )
    rows = [
        census(period, ks)
        for period in (
            (2,),
            (3,),
            (4,),
            (2, 3),
            (2, 4),
            (2, 2, 3),
            (3, 4),
            (2, 2, 2, 3),
            (2, 3, 3),
            (2, 2, 4),
            (2, 3, 4),
        )
    ]
    require(len(ks) == 1024, 'entire original translate bank')
    require(
        all(not row['unresolved'] for row in rows),
        'all specified translate orbits resolved',
    )
    require(
        all(row['nonzero_negative'] for row in rows[:9]),
        'nine stated tails have negative survivors',
    )
    require(rows[5]['nonzero_negative'] == [-1322], 'unique 223 survivor in the bank')
    require(rows[6]['nonzero_negative'] == [-7354], 'unique 34 survivor in the bank')
    require(
        not rows[9]['negative'] and not rows[10]['negative'],
        '224 and 234 have no negative survivor',
    )
    (OUTPUT / 'translate_census.json').write_text(
        json.dumps(
            dict(guard=dict(residue=n, modulus=2 ** len(p)), ks=ks, rows=rows), indent=2
        )
        + '\n'
    )


if __name__ == '__main__':
    main()
