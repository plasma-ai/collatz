"""All-time first-exit energy via the integer-by-integer induced graph.

Same starts n<4096. Exact events independently checked against finite exits.
Cycles are recognized by graph closure, never by an assumed convergence flag.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import isqrt

from .exit_partitions import exits, require


def enc(x):
    if isinstance(x, F):
        return {'exact': str(x), 'decimal': float(x)}
    raise TypeError(type(x))


def run(q, c):
    limit = 4096
    parent = list(range(limit))
    size = [0] * limit
    minimum = list(range(limit))
    closed = [False] * limit

    def weight(m):
        w = isqrt(isqrt(m))
        return w if w**4 == m else w + 1

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    E = 0
    P = 0
    snapshots = {}
    psnapshots = {}
    events = []
    reverse_witness = None
    for n in range(1, limit):
        if n in [256, 512, 1024, 2048]:
            snapshots[n] = E
            psnapshots[n] = P
        dest = n // 2 if n % 2 == 0 else (q * n + c) // 2
        forward = dest if dest <= n else None
        inverse = (2 * n - c) // q if (2 * n - c) % q == 0 else None
        if inverse is not None and (not (0 < inverse < n and inverse % 2)):
            inverse = None
        a = find(forward) if forward is not None and forward < n else None
        b = find(inverse) if inverse is not None else None
        neighbors = [x for x in (a, b) if x is not None]
        unique = set(neighbors)
        old_energy = sum(size[r] ** 2 for r in unique if not closed[r])
        total_size = 1 + sum(size[r] for r in unique)
        m = min([n] + [minimum[r] for r in unique])
        w = weight(m)
        old_price = sum(
            weight(minimum[r]) * size[r] ** 2 for r in unique if not closed[r]
        )
        absorbed = (
            any(closed[r] for r in unique)
            or len(neighbors) != len(unique)
            or forward == n
        )
        new_energy = 0 if absorbed else total_size**2
        new_price = w * new_energy
        pdelta = new_price - old_price
        delta = new_energy - old_energy
        u = size[a] if a is not None and (not closed[a]) else 0
        v = size[b] if b is not None else 0
        require(b is None or not closed[b], 'b is None or not closed[b]')
        if a is not None and b is not None and (a != b) and (not closed[a]):
            kind = 'merge'
            gain = 2 * u * v
            annex = 2 * (u + v) + 1
            loss = 0
            require(delta == gain + annex, 'delta == gain + annex')
            if v > u and reverse_witness is None:
                reverse_witness = dict(n=n, forward=forward, inverse=inverse, u=u, v=v)
        elif absorbed:
            kind = 'absorb'
            gain = annex = 0
            loss = old_energy
            require(delta == -loss, 'delta == -loss')
        else:
            kind = 'annex' if unique else 'singleton'
            gain = loss = 0
            annex = 2 * (total_size - 1) + 1
            require(delta == annex, 'delta == annex')
        rank_credit = (
            0
            if absorbed
            else sum((weight(minimum[r]) - w) * size[r] ** 2 for r in unique)
        )
        weighted_loss = old_price if absorbed else 0
        weighted_gain = w * gain
        weighted_annex = w * annex
        require(
            pdelta == weighted_gain + weighted_annex - rank_credit - weighted_loss,
            'pdelta == weighted_gain + weighted_annex - rank_credit - weighted_loss',
        )
        events.append(
            dict(
                n=n,
                kind=kind,
                u=u,
                v=v,
                gain=gain,
                annex=annex,
                loss=loss,
                delta=delta,
                minimum=m,
                weight=w,
                weighted_gain=weighted_gain,
                weighted_annex=weighted_annex,
                rank_credit=rank_credit,
                weighted_loss=weighted_loss,
                weighted_delta=pdelta,
            )
        )
        parent[n] = n
        size[n] = total_size
        minimum[n] = m
        closed[n] = absorbed
        for r in unique:
            parent[r] = n
        E += delta
        P += pdelta
    snapshots[limit] = E
    psnapshots[limit] = P
    rows = []
    for A in [256, 512, 1024, 2048, 4096]:
        _, atoms, _ = exits(q, c, A)
        require(
            snapshots[A] == sum(len(src) ** 2 for src in atoms.values()),
            'snapshots[A] == sum((len(src) ** 2 for src in atoms.values()))',
        )
        require(
            psnapshots[A]
            == sum(weight(min(src)) * len(src) ** 2 for src in atoms.values()),
            'psnapshots[A] == sum((weight(min(src)) * len(src) ** 2 for src in atoms.values()))',
        )
        if A == 4096:
            continue
        panel = [e for e in events if A <= e['n'] < 2 * A]
        G = sum(e['gain'] for e in panel)
        W = sum(e['annex'] for e in panel)
        L = sum(e['loss'] for e in panel)
        WG = sum(e['weighted_gain'] for e in panel)
        WA = sum(e['weighted_annex'] for e in panel)
        RC = sum(e['rank_credit'] for e in panel)
        WL = sum(e['weighted_loss'] for e in panel)
        require(
            snapshots[2 * A] - snapshots[A] == G + W - L,
            'snapshots[2 * A] - snapshots[A] == G + W - L',
        )
        require(
            psnapshots[2 * A] - psnapshots[A] == WG + WA - RC - WL,
            'psnapshots[2 * A] - psnapshots[A] == WG + WA - RC - WL',
        )
        rows.append(
            dict(
                A=A,
                E=snapshots[A],
                next_E=snapshots[2 * A],
                P=psnapshots[A],
                next_P=psnapshots[2 * A],
                weighted_merger=WG,
                weighted_annex=WA,
                rank_credit=RC,
                weighted_absorption=WL,
                weighted_normalized_drift=F(psnapshots[2 * A], A)
                - F(12, 5) * F(psnapshots[A], A),
                merger_gain=G,
                annex_gain=W,
                absorption=L,
                normalized_drift=F(snapshots[2 * A], A) - F(12, 5) * F(snapshots[A], A),
                merges=sum(e['kind'] == 'merge' for e in panel),
                largest_loss=max(panel, key=lambda e: e['loss']),
                largest_merge=max(panel, key=lambda e: e['gain']),
            )
        )
    return dict(
        q=q,
        c=c,
        source_cutoff=limit,
        mass_order_counterexample=reverse_witness,
        rows=rows,
        events=events,
    )
