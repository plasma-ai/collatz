"""First tests beyond eligible triple closure, on actual ordinary paths."""

from __future__ import annotations

import itertools

from .checks import require
from .literal_closure import close
from .ternary_tests import literal, odd_part, path


def quintics(vals, active=None):
    vals = sorted(vals)
    exponents = {t: odd_part(t + 1)[1] for t in vals}
    pp = [
        (
            a,
            b,
            c,
            (a + 1) * (b + 1) * (c + 1),
            a * b * c,
            exponents[a] + exponents[b] + exponents[c],
        )
        for a, b, c in itertools.combinations_with_replacement(vals, 3)
    ]
    nn = [
        (d, e, (d + 1) * (e + 1), d * e, exponents[d] + exponents[e])
        for d, e in itertools.combinations_with_replacement(vals, 2)
    ]
    if active is not None:
        active = set(active)
        nn_active = [row for row in nn if row[0] in active or row[1] in active]
    new = {}
    tested = 0
    for a, b, c, pn, pd, pe in pp:
        negative_rows = (
            nn if active is None or any((t in active for t in (a, b, c))) else nn_active
        )
        for d, e, nn_, nd, ne in negative_rows:
            if pe <= ne:
                continue
            if d in (a, b, c) or e in (a, b, c):
                continue
            numerator, denominator = (pn * nd, pd * nn_)
            difference = numerator - denominator
            tested += 1
            if difference <= 0 or denominator % difference:
                continue
            t = denominator // difference
            if t in vals:
                continue
            require(
                t % 2 == 1 and t % 3 == 0 and (t % 9 != 0),
                'Exact obligation failed: t % 2 == 1 and t % 3 == 0 and (t % 9 != 0)',
            )
            new.setdefault(t, (a, b, c, d, e))
    return (new, tested)


def run(data):
    out = {}
    statesets = [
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
    ]
    for start in [95, 127, 1001, 10001, 100001]:
        statesets.append((f'path{start}', [n for n in path(start, 20) if n % 3]))
    for name, states in statesets:
        rows = [(n, odd_part(3 * n + 1)[1], odd_part(3 * n + 1)[0]) for n in states]
        closed = close(rows, 3, 1)
        require(closed['complete'], "Exact obligation failed: closed['complete']")
        new, tested = quintics(closed['values'])
        out[name] = dict(
            states=states,
            ternary=closed['values'],
            new=new,
            literal=literal(sorted(new)),
            tested=tested,
        )
    return out
