"""Physical-original nonvanishing predicate and full native zero controls."""

from __future__ import annotations

import contextlib
import io
import json
import math

from . import native, native_fixtures as fixtures
from .even_common import BASE, demand


def predicate(a, b):
    g = math.gcd(a, b)
    if not g:
        return False, [0, 0], 0
    a, b = a // g, b // g
    return abs(a) > 1 or a * b >= 0, [a, b], g


def replay():
    with contextlib.redirect_stdout(io.StringIO()):
        data = native.fixtures()
    records = []
    demand(
        data['test1']['A_rootideal'] == data['test1']['Y0'] == 0,
        'complete identically zero source fixture',
    )
    cases = [
        ('rootideal', 0, 0, 36 * data['test1']['t0'] - 5, [0, 0], data['test1']['y0']),
        # zeta=N+1, so its complete original pair is (a,a+b).
        ('zeta', 1, 1 - fixtures.Z0, fixtures.X0, [1, -fixtures.Z0], fixtures.Z0),
        # v=(N+5)/36; multiply the full pair by36 before its primitive refund.
        (
            'gamma',
            115,
            5 * 115 - 36 * 115 * fixtures.V0,
            fixtures.X0,
            [115, -115 * fixtures.V0],
            fixtures.V0,
        ),
    ]
    for name, a, b, N, scalar_pair, scalar_source in cases:
        good, pair, g = predicate(a, b)
        demand(not good and a * N + b == 0, 'positive zero fixture is rejected')
        records.append(
            dict(
                name=name,
                source=str(N),
                raw_pair=list(map(str, [a, b])),
                content=str(g),
                primitive_pair=list(map(str, pair)),
                scalar_source=str(scalar_source),
                scalar_pair=list(map(str, scalar_pair)),
                positive_original_predicate=good,
            )
        )
    for name, N in [('3x-1@5', 5), ('3x-1@17', 17), ('5x+1@13', 13), ('5x+1@17', 17)]:
        row = data['controls'][name]
        a, b = row['P'] - row['Q'], row['c']
        good, pair, g = predicate(a, b)
        demand(not good and a * N + b == 0, 'full native control cycle remains')
        records.append(
            dict(
                name=name,
                source=N,
                raw_pair=[a, b],
                content=g,
                primitive_pair=pair,
                positive_original_predicate=good,
            )
        )
    demand(
        records == json.loads((BASE / 'even_positive_controls.json').read_text()),
        'all physical-original zero controls',
    )
    return {'positive_zero_fixtures': 3, 'cycle_equations': 4, 'full_reset_terms': 40}
