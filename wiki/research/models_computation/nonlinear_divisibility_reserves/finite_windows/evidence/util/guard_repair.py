"""First tests of an upper-envelope switch and actual Bellman propagation."""
from __future__ import annotations

import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from .check import ROOT, horizon, macro, rank, require, step, val, window

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def base(m):
    return rank(m, Fraction(2))


def upper(m):
    if m == 1:
        return 0
    h, N = m.bit_length(), horizon(m, Fraction(2))
    return (h + N) ** 2 + N


def guarded(m):
    """Pay an unresolved window the unconditional upper envelope."""
    if m == 1 or window(m, horizon(m, Fraction(2)))[2]:
        return base(m)
    return upper(m)


@lru_cache(maxsize=10000)
def closed(m, depth):
    """Actual finite Bellman closure; no independent endpoint realization."""
    if m == 1 or depth == 0:
        return guarded(m)
    u, w, _, _, _ = macro(m)
    return max(guarded(m), w + closed(u, depth - 1))


def run(reset_rows):
    chain = (145, 109, 41, 31, 121)
    rows = []
    for m, u in zip(chain, chain[1:]):
        actual, w, _, _, _ = macro(m)
        require(actual == u, 'one compatible critical chain')
        require(base(m) == w + base(u), 'zero baseline margin')
        rows.append(
            {
                'm': m,
                'u': u,
                'w': w,
                'baseline': [base(m), base(u)],
                'halted_windows': [
                    window(m, horizon(m, Fraction(2)))[2],
                    window(u, horizon(u, Fraction(2)))[2],
                ],
                'guarded_values': [guarded(m), guarded(u)],
                'guarded_margin': guarded(m) - guarded(u) - w,
            }
        )
    failures = []
    for depth, m in ((0, 41), (1, 109), (2, 145)):
        u, w, _, _, _ = macro(m)
        fm, fu = closed(m, depth), closed(u, depth)
        require(fm < fu + w, 'finite closure boundary failure')
        failures.append(
            {
                'closure_depth': depth,
                'm': m,
                'u': u,
                'w': w,
                'ranks': [fm, fu],
                'margin': fm - fu - w,
            }
        )

    # Literal native edge checks for the F_2 lift, including the entire packet.
    fixture = (
        ROOT
        / 'wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/assets/tests.json'
    )
    # Match the maintained source construction directly, rather than guessing
    # an asset key or weakening the corpus domain.
    import importlib.util

    model_path = fixture.parents[1] / 'util/readout.py'
    spec = importlib.util.spec_from_file_location('retained_readout', model_path)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    sources, packet = reader.expected_sources()

    def even(n):
        if n == 1:
            return 0
        a = val(n)
        return a + base(n >> a)

    def full(n):
        if n == 1 or n % 2 == 0:
            return even(n)
        _, _, E, k, _ = macro(n)
        return even(E) + k

    native = []
    for n in sources:
        require(n > 1 and n % 3, 'native unit source')
        u = step(n)
        a, b = full(n), full(u)
        require(a >= b + 1, 'literal native F_2 lift payment')
        native.append(
            {'n': n, 'next': u, 'rank': a, 'next_rank': b, 'margin': a - b - 1}
        )

    insertion = []
    for row in reset_rows[::4]:
        m, mp, y = row['m'], row['inserted'], row['landing']
        fm, fp, fy = base(m), base(mp), base(y)
        insertion.append(
            {
                'h': row['h'],
                'D': row['D'],
                'F_original': fm,
                'F_inserted': fp,
                'F_landing': fy,
                'source_change': fp - fm,
                'path_margin': fp - fy - row['D'],
            }
        )

    out = {
        'critical_chain': rows,
        'failed_repairs': failures,
        'native_sources': len(native),
        'packet_sources': len(packet),
        'native_min_margin': min(row['margin'] for row in native),
        'native_rows': native,
        'climb_response': insertion,
    }
    (HERE / 'guard_results.json').write_text(json.dumps(out, indent=2) + '\n')
    return {k: v for k, v in out.items() if k != 'native_rows'}
