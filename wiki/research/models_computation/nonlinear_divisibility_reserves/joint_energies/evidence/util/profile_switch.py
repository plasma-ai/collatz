"""Literal one-exit switch guards coupled to adjacent-profile energies.

This defines an explicit, total interpretation of a local switching
repair; it does not assume a finite future trajectory.
"""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Callable
from functools import lru_cache
from pathlib import Path

from util.energies import cd, exit_odd, require

EV = Path(__file__).resolve().parents[1]


def transition(n: int) -> tuple[int, int]:
    """Return the literal even-to-even exit and its native step count."""
    if n == 1:
        return (1, 0)
    e, k = exit_odd(n // 2)
    return (e, k + 1)


def guard(n: int) -> tuple[int, int, int]:
    """Compare the two actual consecutive odd-run lengths."""
    if n == 1:
        return (0, 0, 0)
    e, cost = transition(n)
    _, nextcost = transition(e)
    k, nextk = (cost - 1, max(0, nextcost - 1))
    return (k, nextk, int(k != nextk))


@lru_cache(maxsize=100000)
def features(n: int) -> tuple[int, ...]:
    """Compute the eight total local and adjacent-energy features."""
    if n == 1:
        return (0,) * 8
    H = n.bit_length()
    P = [a - b for a, b in cd.table(n, 1)]
    sigma = guard(n)[2]
    J = [sum(h**p * (P[h] - P[h + 1]) ** 2 for h in range(2, H)) for p in range(3)]
    return (H, H * H * cd.model.valuation(n + 10), *J, *(sigma * x for x in J))


NAMES = ['H', 'H2_b10', 'J0', 'J1', 'J2', 'switch_J0', 'switch_J1', 'switch_J2']


def lifted(f: Callable[[int], int], n: int) -> int:
    """Lift an even reserve by its finite odd-exit clock."""
    e, k = exit_odd(n)
    return f(e) + k


def exact_balance() -> dict[str, object]:
    """Apply the retained exact marginal balance to the new columns."""
    data = json.loads((EV / 'assets/separable_integer_groups.json').read_text())
    sums = [0] * len(NAMES)
    guard_pair = defaultdict(int)
    for w, sources in data['groups']:
        w = int(w)
        for n in sources:
            e, _ = transition(n)
            for i, (a, b) in enumerate(zip(features(n), features(e))):
                sums[i] += w * (a - b)
            for x, sign in ((n, 1), (e, -1)):
                P = [a - b for a, b in cd.table(x, 1)]
                H = x.bit_length()
                sig = guard(x)[2]
                for h in range(2, H):
                    guard_pair[H, h, P[h], P[h + 1], sig] += sign * w
    positives = [(key, v) for key, v in guard_pair.items() if v > 0]
    return {
        'weighted_drops': dict(zip(NAMES, map(str, sums))),
        'guarded_adjacent_nonzero_coordinates': sum(
            v != 0 for v in guard_pair.values()
        ),
        'positive_indicator': {'key': positives[0][0], 'drop': str(positives[0][1])},
    }


def small_cone() -> dict[str, object]:
    """Search every even ternary unit through the declared bound."""
    rows = []
    for n in range(2, 65537, 2):
        if n % 3:
            e, cost = transition(n)
            diff = [a - b for a, b in zip(features(n), features(e))]
            rows.append((n, e, cost, diff))
    direct = next((row for row in rows if max(row[3]) <= 0), None)
    restrictions = []
    for candidate, col in (('S0+cJ0+aH', 2), ('S0+c_switch_J0+aH', 5)):
        obstruction = next(
            (row for row in rows if max((row[3][i] for i in (0, 1, col))) <= 0), None
        )
        restrictions.append({'candidate': candidate, 'nonpositive_row': obstruction})
    return {
        'sources': len(rows),
        'all_eight_nonpositive_row': direct,
        'three_term_cones': restrictions,
    }


def native_first_tests() -> dict[str, object]:
    """Replay the named native edges and four signed control cycles."""
    rows = []
    for n in (514, 560, 517, 523, 14, 20):
        m = cd.model.step(n)
        sn, kn = exit_odd(n)
        sm, km = exit_odd(m)
        rows.append(
            {
                'source': n,
                'target': m,
                'even_representatives': [sn, sm],
                'clocks': [kn, km],
                'guards': [guard(sn), guard(sm)],
                'S0_rank_drop': features(sn)[1] + kn - features(sm)[1] - km,
                'switch_J0_drop': features(sn)[5] - features(sm)[5],
                'feature_source': features(sn),
                'feature_target': features(sm),
            }
        )
    controls = []
    for a, b, cycle in cd.model.CONTROL_CYCLES:
        ds = []
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(x > 1 and cd.model.step(x, a, b) == y, 'exact switch obligation')
            f = lambda z: sum(features(z))
            ds.append(lifted(f, x) - lifted(f, y))
        require(sum(ds) == 0 and min(ds) <= 0, 'exact switch obligation')
        controls.append({'map': [a, b], 'start': cycle[0], 'drops': ds})
    return {'named_edges': rows, 'control_cycles': controls}


def check() -> dict[str, object]:
    """Check exact cone signs, native counterexamples and control cycles."""
    balance = exact_balance()
    native = native_first_tests()
    cones = small_cone()
    drops = [int(v) for v in balance['weighted_drops'].values()]
    require(
        drops[:2] == [0, 0] and all(v < 0 for v in drops[2:]),
        'zero local columns and negative gradient columns',
    )
    require(
        balance['guarded_adjacent_nonzero_coordinates'] == 12011,
        'declared nonzero guarded indicators',
    )
    require(
        balance['positive_indicator']['key'] == (22, 4, 0, 2, 1)
        and int(balance['positive_indicator']['drop']) > 0,
        'specific guarded indicator escapes the balance',
    )
    require(
        cones['all_eight_nonpositive_row']
        == (14, 26, 4, [-1, -2, -5, -15, -47, -5, -15, -47]),
        'all eight features fail on the literal four-step path',
    )
    for x, y in zip((14, 7, 11, 17), (7, 11, 17, 26)):
        require(
            x > 1 and x % 3 and cd.model.step(x) == y,
            'literal unit and halt guards on the four-step path',
        )
    require(cones['sources'] == 21846, 'declared even-source range')
    return {'balance': balance, 'native': native, 'cones': cones}
