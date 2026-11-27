"""Close only eligible ordinary rows under the signed-weight-one triple law."""

from __future__ import annotations

from fractions import Fraction

from .checks import require
from .ternary_tests import FIX, literal, odd_part, support, triples


def close(rows, m, c, cap=100):
    vals = {min(m * n, 2**e * y) for n, e, y in rows}
    initial = set(vals)
    S = support([Fraction(x) for t in vals for x in (t, t + 1)])
    stages = [len(vals)]
    parents = {}
    while True:
        new = triples(sorted(vals))
        eligible = {
            t: par for t, par in new.items() if any((r[3] for r in literal([t], m, c)))
        }
        if not eligible:
            complete = True
            break
        vals.update(eligible)
        parents.update(eligible)
        stages.append(len(vals))
        if len(vals) > cap:
            complete = False
            break
    allrows = literal(sorted(vals), m, c)
    require(
        len(allrows) == len(vals) and all((r[3] for r in allrows)),
        'Exact obligation failed: len(allrows) == len(vals) and all((r[3] for r in allrows))',
    )
    require(
        set(support([Fraction(x) for t in vals for x in (t, t + 1)])) <= set(S),
        'Exact obligation failed: set(support([Fraction(x) for t in vals for x in (t, t + 1)])) <= set(S)',
    )
    graph = {n: y for n, e, y, _ in allrows}
    cycles = set()
    for n in graph:
        seen = []
        while n in graph and n not in seen:
            seen.append(n)
            n = graph[n]
        if n in seen:
            cyc = seen[seen.index(n) :]
            cycles.add(tuple(sorted(cyc)))
    return dict(
        support=S,
        initial=sorted(initial),
        values=sorted(vals),
        stages=stages,
        complete=complete,
        parents=parents,
        literal=allrows,
        cycles=sorted(cycles),
    )


def run(data):
    out = {}
    for name, F in FIX.items():
        if name in ['R47', 'Q47']:
            continue
        out[name] = close(F['rows'], F['mult'], F['c'])
    for name, states in [
        ('path143', [143, 215, 323, 485, 91]),
        (
            'path55',
            [
                55,
                83,
                125,
                47,
                71,
                107,
                161,
                121,
                91,
                137,
                103,
                155,
                233,
                175,
                263,
                395,
                593,
                445,
                167,
                251,
            ],
        ),
    ]:
        rows = []
        for n in states:
            y, e = odd_part(3 * n + 1)
            rows.append((n, e, y))
        out[name] = close(rows, 3, 1)
    return out
