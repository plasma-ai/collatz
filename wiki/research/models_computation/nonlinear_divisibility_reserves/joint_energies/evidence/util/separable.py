"""Exact native checks; no numerical optimizer or private input is used."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from util.energies import cd, exit_odd
from util.mixed import obs

HERE = Path(__file__).resolve().parents[1] / 'assets'
EV = HERE.parent


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""
    record = json.loads((HERE / 'separable_integer_groups.json').read_text())
    balance = defaultdict(int)
    pair_balance = defaultdict(int)
    edges = set()
    mass = clock = native_edges = 0
    for weight, sources in record['groups']:
        w = int(weight)
        if w <= 0:
            raise ArithmeticError('strictly positive integer weights required')
        for n in sources:
            if n in edges or n <= 2 or n % 2 or (not n % 3):
                raise ArithmeticError('distinct even unit sources required')
            edges.add(n)
            e, k = exit_odd(n // 2)
            x = n
            for _ in range(k + 1):
                if x <= 1 or not x % 3:
                    raise ArithmeticError('native interior guard')
                x = cd.model.step(x)
            if x != e:
                raise ArithmeticError('literal exit mismatch')
            for x, sign in ((n, 1), (e, -1)):
                f = cd.model.observations(x)[0]
                table = cd.table(x, 1)
                P = [a - b for a, b in table]
                H = x.bit_length()
                balance['f', *f] += sign * w
                for h in range(2, H + 1):
                    balance['g', H, h, P[h]] += sign * w
                for h in range(2, H):
                    pair_balance[H, h, P[h], P[h + 1]] += sign * w
            mass += w
            clock += w * (k + 1)
            native_edges += k + 1
    if any(balance.values()) or min(mass, clock) <= 0:
        raise ArithmeticError('exact separable balance failed')

    def extended(n: int) -> list[int]:
        f, Q = obs(n)
        tab = cd.table(n, 1)
        Q2 = sum((h * h * (a - b) ** 2 for h, (a, b) in enumerate(tab) if h >= 2))
        return [*f, *Q, Q2]

    returns = []
    for a, b in ((27310706, 23043410), (370208114, 312363098)):
        nexta = exit_odd(a // 2)[0]
        nextb = exit_odd(b // 2)[0]
        returns.append(
            {
                'source': a,
                'target': b,
                'Fplus_source': extended(a),
                'Fplus_target': extended(b),
                'next_source_F0': obs(nexta),
                'next_target_F0': obs(nextb),
                'lookahead_one_equal': obs(nexta) == obs(nextb),
            }
        )
    positives = [(key, value) for key, value in pair_balance.items() if value > 0]
    out = {
        'exact_balance': True,
        'support': len(edges),
        'weight_groups': len(record['groups']),
        'coordinate_count': len(balance),
        'native_edges_replayed': native_edges,
        'positive_clock': str(clock),
        'Fplus_return_checks': returns,
        'adjacent_pair_nonzero_coordinates': sum(
            v != 0 for v in pair_balance.values()
        ),
        'adjacent_pair_positive_coordinates': len(positives),
        'one_escaping_natural_indicator': {
            'key': positives[0][0],
            'positive_drop': str(positives[0][1]),
        },
    }
    cd.require(
        (len(edges), len(record['groups']), len(balance), native_edges)
        == (2713, 1640, 3433, 6300),
        'complete exact separable certificate',
    )
    cd.require(
        max((len(str(weight)) for weight, _ in record['groups'])) == 491,
        'maximum integer weight length',
    )
    cd.require(
        all(not r['lookahead_one_equal'] for r in returns),
        'one even-exit lookahead separates both short returns',
    )
    return out
