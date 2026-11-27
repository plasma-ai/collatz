"""Replay two-edge information returns and the retained Q2 distinctions."""

from __future__ import annotations

import json
from pathlib import Path

from util.energies import cd, exit_odd, require
from util.mixed import obs

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""
    data = json.loads((ASSETS / 'two_edge_returns.json').read_text())
    rows = data['witnesses']
    require(len(rows) == 19, 'retained distinct return witnesses')
    require(len({r['source'] for r in rows}) == 19, 'distinct sources')
    for row in rows:
        a, b, c = (row[key] for key in ('source', 'middle', 'target'))
        require((a - 50) % 64 == 0, 'structured source')
        s = (a - 50) // 64
        require(s % 12 in (5, 9), 'native parameter domain')
        require(b == 48 * s + 38 and c == 54 * s + 44, 'two literal exits')
        for n, e, clock in ((a, b, 1), (b, c, 2)):
            require(n > 2 and n % 2 == 0 and (n % 3 != 0), 'even unit')
            require(exit_odd(n // 2) == (e, clock), 'compressed edge and clock')
            x = n
            for _ in range(clock + 1):
                require(x > 1 and x % 3 != 0, 'native halt and unit guard')
                x = cd.model.step(x)
            require(x == e, 'literal native endpoint')
        require(obs(a) == obs(c), 'returned F0 observation')
        values = []
        for n in (a, c):
            P = [u - v for u, v in cd.table(n, 1)]
            values.append(sum(h * h * P[h] ** 2 for h in range(2, len(P))))
        require(values == [row['Q2_source'], row['Q2_target']], 'exact Q2 values')
        require(values[0] != values[1], 'these returns do not return Q2')
    require(
        obs(27310706) == ((17, 25, 1, 0, 2), (121, 1389)), 'first pinned observation'
    )
    require(
        obs(370208114) == ((41, 29, 1, 0, 2), (183, 2196)), 'second pinned observation'
    )
    lines = (ASSETS / 'terminal_transitions.txt').read_text().splitlines()
    table = tuple(tuple(map(int, line.split())) for line in lines[1:])
    require(
        int(lines[0]) == 20916 and table == cd.model.transition_table(),
        'search table equals canonical product',
    )
    return {'native_two_edge_returns': len(rows), 'Q2_distinctions': len(rows)}
