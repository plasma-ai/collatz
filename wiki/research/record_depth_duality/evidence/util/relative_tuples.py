"""Exact common-residue tuple dynamics; finite tests of spatial descent."""

from __future__ import annotations

from itertools import combinations

from .anchored_cuts import word
from .native import require


def B(x):
    return (4 * x + 1) // 3


def edges(t, e):
    if e == 1:
        return (
            {tuple(2 * x // 3 for x in t)} if all(x % 3 == 0 for x in t) else set()
        )
    return {tuple(B(r + x) - B(r) for x in t) for r in range(3)}


def arena(points, diameter):
    states = list(combinations(range(1, diameter + 1), points - 1))
    ids = {t: i for i, t in enumerate(states)}
    ed = {e: [] for e in [1, 2]}
    for t in states:
        for e in [1, 2]:
            ed[e].append({ids[u] for u in edges(t, e) if u[-1] <= diameter})
    return (states, ed)


def game(points, diameter, run_bound):
    states, ed = arena(points, diameter)
    nexts = {'A': ['B1'], 'B1': ['A', 'B2' if run_bound else 'B1']}
    if run_bound:
        nexts['B2'] = ['A']
    sets = {mode: set(range(len(states))) for mode in nexts}
    rounds = 0
    while True:
        new = {
            mode: {
                s
                for s in sets[mode]
                if all(
                    ed[1 if mode == 'A' else 2][s] & sets[nxt] for nxt in nexts[mode]
                )
            }
            for mode in nexts
        }
        rounds += 1
        if new == sets:
            break
        sets = new
    witness = {mode: [states[i] for i in sorted(group)] for mode, group in sets.items()}
    return {
        'points': points,
        'diameter': diameter,
        'bounded_B_runs': run_bound,
        'rounds': rounds,
        'sizes': {k: len(v) for k, v in witness.items()},
        'states': witness if sum(map(len, witness.values())) < 150 else None,
    }


def survive(points, diameter, w):
    states, ed = arena(points, diameter)
    active = set(range(len(states)))
    least_size = len(active)
    for j, e in enumerate(w, 1):
        active = {t for s in active for t in ed[e][s]}
        least_size = min(least_size, len(active))
        if not active:
            return {'points': points, 'diameter': diameter, 'dies_at': j}
    return {
        'points': points,
        'diameter': diameter,
        'survives': len(w),
        'last_states': len(active),
        'smallest_nonempty_population': least_size,
    }


def run():
    checks = 0
    for lower in range(60):
        for u, v in combinations(range(1, 13), 2):
            t = (u, v)
            got = tuple(B(lower + x) - B(lower) for x in t)
            require(got in edges(t, 2), 'got in edges(t, 2)')
            if lower % 3 == 0 and u % 3 == v % 3 == 0:
                require(
                    tuple(2 * (lower + x) // 3 - 2 * lower // 3 for x in t)
                    in edges(t, 1),
                    'literal common-base A edge belongs to the relative relation',
                )
            checks += 1
    result = {'literal_triple_checks': checks, 'games': [], 'survivals': []}
    w = word(2000)
    for points, ds in [(2, [3]), (3, [6, 12, 24, 48]), (4, [12, 24])]:
        for d in ds:
            for mode in [False, True]:
                result['games'].append(game(points, d, mode))
            result['survivals'].append(survive(points, d, w))
    return result
