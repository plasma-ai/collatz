"""Bounded, exact-source test of residue/height packet Schur potentials.

No all-time quinary claim. All sums concern clocks 0..8 log2 A.
Positive integral vectors are read from the retained asset and replayed using
exact arithmetic. No floating proposal or convergence assumption is used.
"""

from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def require(ok, why):
    if not ok:
        raise ValueError(why)


def step(v, q, c):
    return v // 2 if v % 2 == 0 else (q * v + c) // 2


def push(f, q, c):
    out = Counter()
    for v, p in f.items():
        out[step(v, q, c)] += p
    return out


def fraction(x):
    return [x.numerator, x.denominator]


def run(q, c, A, asset):
    k = A.bit_length() - 1
    t = 8 * k
    Y = math.isqrt(math.isqrt(A**3))
    N = 2 * A - 1
    f = Counter(dict.fromkeys(range(1, N + 1), 1))
    g = Counter(dict.fromkeys(range(Y, N + 1), 1))
    packets = Counter({(0, n): 1 for n in range(1, Y)})
    hrows = []
    frows = []
    for s in range(t + 1):
        require(sum(f.values()) == N, 'original source conservation')
        hrows.append({a: p - g[a] for a, p in f.items() if A <= a < 2 * A and p > g[a]})
        frows.append({a: p for a, p in f.items() if A <= a < 2 * A})
        if s == t:
            break
        f = push(f, q, c)
        ng = Counter()
        for v, p in g.items():
            u = step(v, q, c)
            if u < Y:
                packets[s + 1, u] += p
            else:
                ng[u] += p
        g = ng
    active = []
    for (r, u), p in sorted(packets.items()):
        v = u
        sig = []
        for s in range(r, t + 1):
            if A <= v < 2 * A:
                sig.append((s, v))
            v = step(v, q, c)
        if sig:
            active.append((r, u, p, tuple(sig)))
    rows = defaultdict(list)
    for i, (r, u, p, sig) in enumerate(active):
        for row in sig:
            rows[row].append(i)
    reconstructed = [Counter() for s in range(t + 1)]
    for row, idx in rows.items():
        for i in idx:
            reconstructed[row[0]][row[1]] += active[i][2]
    require(
        all(reconstructed[s] == hrows[s] for s in range(t + 1)), 'first-dip identity'
    )
    E = sum(v * v for row in hrows for v in row.values())
    original_energy = sum(v * v for row in frows for v in row.values())
    V = [len(x[3]) for x in active]
    p = [x[2] for x in active]
    K = [Counter() for x in active]
    for idx in rows.values():
        for i in idx:
            K[i].update(idx)
    require(
        sum(p[i] * p[j] * v for i, row in enumerate(K) for j, v in row.items()) == E,
        'Gram identity',
    )
    D = sum(p[i] ** 2 * V[i] for i in range(len(p)))
    M = max(map(len, rows.values()), default=0)
    dup = defaultdict(list)
    for i, x in enumerate(active):
        dup[x[3]].append(i)
    sig, identical = max(dup.items(), key=lambda kv: len(kv[1]), default=((), []))
    cell_ids = {}
    cells = []
    for r, u, _, _ in active:
        key = (u % (q * q), u.bit_length() - 1)
        if key not in cell_ids:
            cell_ids[key] = len(cell_ids)
        cells.append(cell_ids[key])
    size = len(cell_ids)
    R = [Counter() for _ in active]
    for i, row in enumerate(K):
        for j, v in row.items():
            R[i][cells[j]] += v
    supplied = {(r['residue'], r['height']): r['weight'] for r in asset['cell_weights']}
    require(set(supplied) == set(cell_ids), 'complete exact Schur vector domain')
    require(
        all(isinstance(x, int) and x > 0 for x in supplied.values()),
        'positive integral Schur vector',
    )
    iw = [0] * size
    for key, d in cell_ids.items():
        iw[d] = supplied[key]
    lamb = max(
        (
            Fraction(sum(v * iw[d] for d, v in row.items()), V[i] * iw[cells[i]])
            for i, row in enumerate(R)
        ),
        default=Fraction(0),
    )
    potential_bound = sum(
        (
            Fraction(p[i] ** 2 * sum(v * iw[d] for d, v in row.items()), iw[cells[i]])
            for i, row in enumerate(R)
        ),
        Fraction(0),
    )
    require(E <= potential_bound <= lamb * D, 'exact Schur certificate')
    require(lamb >= len(identical), 'identical-signature lower bound')
    # A second candidate uses actual masses, coarsened only at root cells.
    sums = Counter()
    counts = Counter()
    for i, v in enumerate(p):
        sums[cells[i]] += v
        counts[cells[i]] += 1
    pw = [Fraction(sums[d], counts[d]) for d in range(size)]
    mass_bound = sum(
        (
            p[i] ** 2 * sum(v * pw[d] for d, v in row.items()) / pw[cells[i]]
            for i, row in enumerate(R)
        ),
        Fraction(0),
    )
    require(mass_bound >= E, 'mass-informed Schur certificate')
    failures = []
    Pmax = max(p, default=0)
    for s, row in enumerate(hrows):
        weighted = sum(v * v for v in row.values())
        units = sum(len(idx) ** 2 for (age, a), idx in rows.items() if age == s)
        if weighted > Pmax * units:
            failures.append(dict(clock=s, weighted=weighted, units=units, Pmax=Pmax))
    full_witness = [
        dict(age=active[i][0], root=active[i][1], mass=p[i]) for i in identical
    ]
    return dict(
        q=q,
        c=c,
        A=A,
        Y=Y,
        t=t,
        N=N,
        packet_count=len(packets),
        active=len(p),
        cells=size,
        original_energy=original_energy,
        dipped_energy=E,
        diagonal_square_payoff=D,
        M=M,
        Pmax=Pmax,
        identical_columns=len(identical),
        identical_signature=sig,
        identical_packets=full_witness,
        exact_ratio=fraction(Fraction(E, D)) if D else [0, 1],
        schur_lambda=fraction(lamb),
        schur_bound=fraction(potential_bound),
        mass_cell_bound=fraction(mass_bound),
        first_collapse=failures[:1],
        cell_weights=[
            dict(residue=key[0], height=key[1], weight=iw[d])
            for key, d in cell_ids.items()
        ],
    )


def check(checker):
    assets = Path(__file__).parents[1] / 'assets/packet_schur_vectors.json'
    data = json.loads(assets.read_text())
    require(
        {(r['q'], r['c'], r['A']) for r in data}
        == {(q, c, A) for q, c in [(3, 1), (3, -1), (5, 1)] for A in [1024, 4096]},
        'six exact packet panels',
    )
    for asset in data:
        r = run(asset['q'], asset['c'], asset['A'], asset)
        for key in [
            'dipped_energy',
            'diagonal_square_payoff',
            'M',
            'identical_columns',
        ]:
            require(r[key] == asset[key], 'named packet invariant ' + key)
        if (r['q'], r['c']) == (3, 1):
            require(r['M'] == r['identical_columns'], 'uniform row optimum is M')
            packets = r['identical_packets']
            expected = (21, 39) if r['A'] == 1024 else (96, 330)
            require(
                (sum(v['mass'] for v in packets), sum(v['mass'] ** 2 for v in packets))
                == expected,
                'identical-signature source masses',
            )
        checker.check(f'exact packet Schur panel {r["q"]}x{r["c"]:+} A={r["A"]}', True)
