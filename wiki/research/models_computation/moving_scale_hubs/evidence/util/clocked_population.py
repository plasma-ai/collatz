"""Exact fixed-clock populations and weighted first-dip packets.

Each original source contributes once per clock. A repeated cycle is detected
per source, never assumed from a catalog. Cycles intersecting the annulus are
continued exactly to the stated cap. Quinary unresolved futures stay explicit.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path


def step(n, q, c):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def trajectory(n, q, c, cap):
    values = []
    seen = {}
    while len(values) <= cap and n not in seen:
        seen[n] = len(values)
        values.append(n)
        n = step(n, q, c)
    return (values, seen.get(n))


def annular_visits(n, q, c, cap, A):
    values, cycle = trajectory(n, q, c, cap)
    for s, v in enumerate(values):
        if A <= v < 2 * A:
            yield (s, v)
    if cycle is not None and len(values) <= cap:
        period = len(values) - cycle
        for offset, v in enumerate(values[cycle:]):
            if A <= v < 2 * A:
                for s in range(len(values) + offset, cap + 1, period):
                    yield (s, v)


def run(q, c, k):
    A = 1 << k
    N = 2 * A - 1
    cap = A + (9 * k + 3) // 4 + 80
    short = 8 * k
    Y = math.isqrt(math.isqrt(A**3))
    f = [Counter() for s in range(cap + 1)]
    g = [Counter() for s in range(cap + 1)]
    packets = Counter()
    resolved = 0
    largest_resolve = 0
    for n in range(1, N + 1):
        values, cycle = trajectory(n, q, c, cap)
        if cycle is not None:
            resolved += 1
            largest_resolve = max(largest_resolve, len(values))
        low = next((s for s, v in enumerate(values) if v < Y), None)
        if low is not None:
            packets[low, values[low]] += 1
        for s, v in enumerate(values):
            if A <= v < 2 * A:
                f[s][v] += 1
                if low is None or s < low:
                    g[s][v] += 1
        if cycle is not None and len(values) <= cap:
            period = len(values) - cycle
            for offset, v in enumerate(values[cycle:]):
                if A <= v < 2 * A:
                    for s in range(len(values) + offset, cap + 1, period):
                        f[s][v] += 1
                        if low is None:
                            g[s][v] += 1
    unit = [Counter() for s in range(cap + 1)]
    h_packet = [Counter() for s in range(cap + 1)]
    active = []
    packet_square_short = 0
    packet_mass_short = 0
    for (r, u), p in packets.items():
        visits = list(annular_visits(u, q, c, cap - r, A))
        if visits:
            active.append((p, r, u))
        for delay, a in visits:
            unit[r + delay][a] += 1
            h_packet[r + delay][a] += p
            if r + delay <= short:
                packet_square_short += p * p
                packet_mass_short += p
    maxima = []
    safe_energy = 0
    bad_energy = 0
    unit_energy = 0
    max_p = max((p for p, r, u in active), default=0)
    counterexample = None
    for s in range(cap + 1):
        h = f[s] - g[s]
        if not h == h_packet[s]:
            raise ValueError('h == h_packet[s]')
        for v, m in g[s].items():
            if not m * q * Y <= (s + 1) * (q * Y + N * s):
                raise ValueError('m * q * Y <= (s + 1) * (q * Y + N * s)')
        e = sum(m * m for m in f[s].values())
        eb = sum(m * m for m in h.values())
        eu = sum(m * m for m in unit[s].values())
        eg = e - eb
        if not eg >= 0:
            raise ValueError('eg >= 0')
        maxima.append((e, s, max(f[s].values(), default=0)))
        if s <= short:
            safe_energy += eg
            bad_energy += eb
            unit_energy += eu
        if counterexample is None and eb > max_p * eu:
            a = max(h, key=lambda v: h[v] ** 2 - max_p * unit[s][v] ** 2)
            labels = [
                dict(age=r, root=u, mass=p)
                for (r, u), p in packets.items()
                if r <= s
                and any(
                    (
                        d == s - r and v == a
                        for d, v in annular_visits(u, q, c, s - r, A)
                    )
                )
            ]
            counterexample = dict(
                s=s,
                total_weighted=eb,
                total_unit=eu,
                active_max_packet=max_p,
                hub=a,
                weighted_mass=h[a],
                unit_mass=unit[s][a],
                labels=labels,
            )
    best = max(maxima)
    best_short = max(maxima[: short + 1])
    unit_row_max = max(
        (max(row.values(), default=0) for row in unit[: short + 1]), default=0
    )
    if not bad_energy <= unit_row_max * packet_square_short:
        raise ValueError('bad_energy <= unit_row_max * packet_square_short')
    if not packet_square_short <= max_p * packet_mass_short:
        raise ValueError('packet_square_short <= max_p * packet_mass_short')
    if not packet_mass_short <= N * (short + 1):
        raise ValueError('packet_mass_short <= N * (short + 1)')
    result = dict(
        q=q,
        c=c,
        A=A,
        Y=Y,
        N=N,
        cap=cap,
        short=short,
        resolved_sources=resolved,
        unresolved_sources=N - resolved,
        latest_resolution=largest_resolve,
        max_clock_energy=dict(value=best[0], clock=best[1], population=best[2]),
        max_short_energy=dict(
            value=best_short[0], clock=best_short[1], population=best_short[2]
        ),
        max_energy_over_A=best[0] / A,
        max_energy_exponent=math.log2(best[0]) / k,
        max_individual_population=max(z[2] for z in maxima),
        energy_short=sum(z[0] for z in maxima[: short + 1]),
        safe_short=safe_energy,
        both_dipped_short=bad_energy,
        unit_short=unit_energy,
        active_max_packet=max_p,
        unit_row_max_short=unit_row_max,
        packet_square_short=packet_square_short,
        packet_mass_short=packet_mass_short,
        packets=len(packets),
        active_packets=len(active),
        max_active_packet=max(active, default=None),
        linear_collapse_counterexample=counterexample,
    )
    return result


def run_checks():
    results = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for k in (10, 12, 13, 15) if q == 3 else (8, 10):
            row = run(q, c, k)
            results.append(row)
            print(
                json.dumps(
                    {
                        k: v
                        for k, v in row.items()
                        if k != 'linear_collapse_counterexample'
                    }
                ),
                flush=True,
            )
    witness_path = Path(__file__).resolve().parents[1] / 'assets/clocked_witnesses.json'
    witness = json.loads(witness_path.read_text())
    expected = witness['plus_collapse']
    panel = next(
        r for r in results if r['q'] == 3 and r['c'] == 1 and r['A'] == expected['A']
    )
    failure = panel['linear_collapse_counterexample']
    if panel['Y'] != expected['Y'] or failure is None:
        raise ValueError('named first-dip collapse domain or witness changed')
    if (
        failure['s'],
        failure['total_weighted'],
        failure['total_unit'],
        failure['active_max_packet'],
    ) != (
        expected['clock'],
        expected['weighted_energy'],
        expected['unit_energy'],
        expected['max_packet'],
    ):
        raise ValueError('named exact-age linear-collapse totals changed')
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        key = 'ternary_exponents' if q == 3 else 'quinary_population_exponents'
        if [r['A'] for r in results if (r['q'], r['c']) == (q, c)] != [
            2**k for k in witness[key]
        ]:
            raise ValueError('fixed population domain changed')
    print(json.dumps({'named_linear_collapse': failure}), flush=True)
