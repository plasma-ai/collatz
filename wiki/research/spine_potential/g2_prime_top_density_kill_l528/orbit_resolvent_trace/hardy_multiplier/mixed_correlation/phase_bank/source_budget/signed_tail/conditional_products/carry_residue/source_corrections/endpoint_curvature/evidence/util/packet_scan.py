"""Exact original-source tests, including periodic tails missed by transients.

All conclusions use integers, and all full-pd labels inspect the whole cycle.
"""

from collections import Counter
from orbit_data import orbit, depth, full_pd, packet_labels


def scan(limit=5000):
    tested = 0
    tail_tested = 0
    witness = None
    smallest = None
    for n in range(3, limit, 2):
        base, (K, _) = orbit(n)
        if not K is not None:
            raise AssertionError('Required check: K is not None')
        cyc = base[K:]
        cap = len(base) + 2 * len(base) + 4
        xs = (base + cyc * (cap // len(cyc) + 1))[: cap + 1]
        labs = packet_labels(xs[:cap])
        hu, hz, cnt = (Counter(), Counter(), Counter())
        eu = ez = 0
        for t in range(cap):
            y, lab = (xs[t + 1], labs[t])
            N = t + 1
            eu += 2 * N - 1
            ez += 2 * N - 1
            for v in range(t):
                key = (t - v, y - xs[v + 1])
                if (lab == 'A1') == (labs[v] == 'A1'):
                    eu += 2 * (2 * hu[key] + 1)
                    hu[key] += 1
                if (lab == 'B') == (labs[v] == 'B'):
                    ez += 2 * (2 * hz[key] + 1)
                    hz[key] += 1
            cnt[lab] += 1
            o, p, q = (cnt[k] for k in ('B', 'A1', 'A0'))
            surplus = 10 * o - 17 * (p + q)
            if N >= K and surplus <= -10:
                break
            if not (N >= n.bit_length() and q and (surplus > 0)):
                continue
            j = N if N < len(base) else K + (N - K) % len(cyc)
            if depth(xs[N]) > 3 or not full_pd(base, K, j):
                continue
            tested += 1
            tail_tested += N >= K
            row = dict(
                n=n,
                N=N,
                K=K,
                o=o,
                p=p,
                q=q,
                EU=eu,
                EZ=ez,
                coefficient=eu - ez,
                full_pd=True,
            )
            if smallest is None or eu - ez < smallest['coefficient']:
                smallest = row
            if eu < ez:
                witness = row
                return dict(
                    limit=limit,
                    tested=tested,
                    tail_tested=tail_tested,
                    witness=witness,
                    smallest=smallest,
                )
    return dict(
        limit=limit,
        tested=tested,
        tail_tested=tail_tested,
        witness=witness,
        smallest=smallest,
    )
