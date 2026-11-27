"""Fixed-arc aligned unit jumps and the charged odd-next transport target.

The continuous phase tests are not actual infinite Collatz orbits. The
written proof supplies the actual-pd occurrence bridge conditionally on H2.
"""

from fractions import Fraction as F
from math import ceil, floor
from util.completion_phase import phase, require


def aligned_events(H, left, right, order):
    lo, hi = H * left, H * right
    events = {}

    def add(y, s, amount):
        events.setdefault(y, {})[s] = events.get(y, {}).get(s, 0) + amount

    for s in range(order + 1):
        k, ratio = phase(s)
        clock = 3 * H / ratio
        for a, b, spacing, weight in [
            (lo, min(hi, clock), 1 / ratio, 1),
            (max(lo, clock), hi, 3 / ratio, 3),
        ]:
            if a >= b:
                continue
            for j in range(floor(a / spacing) + 1, ceil(b / spacing)):
                add(j * spacing, s, weight)
        if lo < clock < hi:
            add(clock, s, 3 * floor(H) - (ceil(3 * H) - 1))
    return {y: {s: a for s, a in row.items() if a} for y, row in events.items()}


def units(H, left, right, M):
    events = aligned_events(H, left, right, M)
    pure = {}
    pair = {}
    for y, row in events.items():
        supp = sorted(row)
        if len(supp) == 1 and row[supp[0]] in (1, 3):
            pure.setdefault(supp[0], []).append((y, row[supp[0]]))
        if len(supp) == 2 and supp[1] == supp[0] + 1 and set(row.values()) <= {1, 3}:
            pair.setdefault(supp[1], []).append((y, row[supp[0]], row[supp[1]]))
    out = []
    for s in range(M + 1):
        chosen = None
        if pure.get(s):
            y, a = pure[s][0]
            chosen = [(y, 3 // a)]
        else:
            for y, a, b in pair.get(s, []):
                for z, c in pure.get(s - 1, []):
                    if c == a:
                        chosen = [(y, 3 // b), (z, -3 // b)]
                        break
                if chosen:
                    break
        require(chosen is not None, 'one or two local jumps give each unit row')
        v = [sum(g * events[y].get(r, 0) for y, g in chosen) for r in range(M + 1)]
        require(v == [3 * int(r == s) for r in range(M + 1)], 'complete aligned 3-unit')
        cost = 2 * sum(abs(g) for _, g in chosen)
        require(cost <= 12, 'all endpoint coefficients are charged')
        out.append(chosen)
    return events, out


def value(H, y, s):
    k, ratio = phase(s)
    return floor(ratio * y) if ratio * y < 3 * H else 3 * floor(ratio * y / 3)


def test(R, left, right, M=96):
    h = 0
    while 3**h * R * (right - left) <= 108:
        h += 1
    H = 3**h * R
    events, un = units(H, left, right, M)
    # Recompute all integer jumps directly at neighboring phase cells,
    # independently of the jump support arithmetic.
    small = aligned_events(H, left, right, 5)
    bs = [H * left] + sorted(small) + [H * right]
    for i, y in enumerate(bs[1:-1], 1):
        before, after = (bs[i - 1] + y) / 2, (y + bs[i + 1]) / 2
        require(
            [value(H, after, s) - value(H, before, s) for s in range(6)]
            == [small[y].get(s, 0) for s in range(6)],
            'direct integer jump check',
        )
    transports = []
    for m in [0, 1, 2, 4, 8, 16, 32, 64]:
        coeff = {}
        for s in range(m + 1):
            K, _ = phase(s)
            w = 3**K * 2 ** (m - s)
            for y, g in un[s]:
                coeff[y] = coeff.get(y, 0) + w * g
        vals = [
            sum(g * events[y].get(s, 0) for y, g in coeff.items()) for s in range(m + 2)
        ]
        expected = [3 ** (phase(s)[0] + 1) * 2 ** (m - s) for s in range(m + 1)] + [0]
        require(vals == expected, 'full transport vector')
        for s in range(m):
            require(
                2 * vals[s + 1] == 3 ** (phase(s + 1)[0] - phase(s)[0]) * vals[s],
                'earlier innovation vanishes',
            )
        nxt = 2 * vals[m + 1] - 3 ** (phase(m + 1)[0] - phase(m)[0]) * vals[m]
        require(nxt % 2 and vals[0] == 3 * 2**m, 'odd next, fixed nonzero q=3')
        cost = 2 * sum(abs(g) for g in coeff.values())
        require(cost <= 36 * (m + 1) * 2**m, 'uniform charged coefficient bound')
        # Share the exact neighboring phase cells whenever selected jumps
        # are adjacent. Unselected intervening jumps retain coefficient zero.
        chain = [0] + [coeff.get(y, 0) for y in sorted(events)] + [0]
        shared = sum(abs(b - a) for a, b in zip(chain, chain[1:]))
        require(shared <= cost, 'shared phase columns do not increase cost')
        transports.append(
            dict(
                m=m,
                l1_endpoint_bound=cost,
                shared_cell_cost=shared,
                N0=vals[0],
                next=nxt,
            )
        )
    return dict(
        R=str(R),
        interval=[str(left), str(right)],
        h=h,
        H=str(H),
        order=M,
        event_count=len(events),
        unit_count=len(un),
        maximum_unit_endpoint_cost=max(2 * sum(abs(g) for _, g in c) for c in un),
        transports=transports,
    )
