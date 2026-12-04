"""Native offset first tests of the terminal boundary excess budget."""

from __future__ import annotations

from fractions import Fraction as F

from .common import require
from .terminal_blocks import PHASES, cycle, graph, slopes, verify_block, w


def inventory(q: int, X: list[int]) -> list[dict[str, object]]:
    """Enumerate actual-source terminal boundaries with mixed anchors."""
    D = 2 ** len(X) - 3 ** sum(x % 2 for x in X)
    rows = []
    for x in X:
        anchors = []
        for a in PHASES:
            good = False
            for b in PHASES:
                for z in (q, 2 * q):
                    c, _, _ = slopes(F(z + b * q, x + a * q))
                    if c.denominator == 1 and D % c.numerator == 0:
                        good = True
            if good:
                anchors.append(a)
        if anchors:
            weights = [w(x + a * q) for a in anchors]
            rows.append(
                {
                    'x': x,
                    'input_anchors': anchors,
                    'spread': max(weights) - min(weights),
                }
            )
    return rows


def run(q: int, start: int) -> dict[str, object]:
    """Check one source inventory and any full terminal schedule."""
    X = cycle(q, start)
    E = 2 * sum(x % 2 for x in X) - len(X)
    rows = inventory(q, X)
    cap = 6 * len(rows) + sum(r['spread'] for r in rows)
    found = graph(q, X, [q, 2 * q], 'numerator_divides_D')
    witness = found['witness']
    blocks = []
    if witness:
        require(cap >= E, 'E <= cap')
        for edge in witness['path']:
            if edge['kind'] != 'transport':
                continue
            old = found['states'][edge['source_state']]
            new = found['states'][edge['target_state']]
            blocks.append(
                verify_block(
                    q,
                    X,
                    old['i'],
                    (-old['v'] // q, F(old['rho'])),
                    (-new['v'] // q, F(new['rho'])),
                    edge['input'],
                    edge['output'],
                    [q, 2 * q][old['j']],
                )
            )
    return {
        'q': q,
        'source': X,
        'source_excess': E,
        'all_mixed_chart_rows': rows,
        'terminal_budget_upper': cap,
        'budget_excludes_terminal': cap < E,
        'equal_anchor_chart_states': len(found['states']),
        'equal_anchor_terminal_walk': witness,
        'checked_transport_blocks': blocks,
    }


def run_all() -> list[dict[str, object]]:
    """Check the complete declared eight-source control list."""
    result = [
        run(q, x)
        for q, x in (
            (5, 19),
            (5, 23),
            (13, 131),
            (13, 211),
            (5, 187),
            (71, 3985),
            (149, 667),
            (1753, 6431),
        )
    ]
    return result
