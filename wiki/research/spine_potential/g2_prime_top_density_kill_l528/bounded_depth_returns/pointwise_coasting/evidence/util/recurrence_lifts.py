"""First test of the new pre-merger noncanonical return under early changes.

The bank entry m=n>>5 and the row y=(x-43699)/768 are fixed rules.
Each input/output is a fixed ordinary integer for its complete replay.
No changing k is treated as an infinite source.
"""

from .recurrence_scope import orbit, order, require
from .recurrence_helpers import envelope


def run():
    rows, hits = ([], [])
    depth_cache = {}
    for k in range(512):
        n = 270271 + 2**19 * k
        m = n >> 5
        xs, xd = orbit(n)
        ys, yd = orbit(m)
        require(xd and yd, ('incomplete continuation', k))
        cutoff = next((t for t, x in enumerate(xs) if order(x) < order(n)))
        b = n.bit_length()
        if cutoff <= b + 1:
            continue
        yi = {y: s for s, y in enumerate(ys)}
        local = []
        raw_hits = []
        for t in range(b + 1, cutoff):
            x = xs[t]
            if x <= 43699 or (x - 43699) % 768:
                continue
            y = (x - 43699) // 768
            if y not in yi or yi[y] <= m.bit_length():
                continue
            raw_hits.append((t, yi[y], x, y))
            for z in (x, y):
                if z not in depth_cache:
                    depth_cache[z] = envelope(z)
            if depth_cache[x] <= 6 and depth_cache[y] <= 7:
                event = dict(
                    k=k,
                    n=n,
                    m=m,
                    t=t,
                    s=yi[y],
                    x=x,
                    y=y,
                    D_x=depth_cache[x],
                    D_y=depth_cache[y],
                )
                local.append(event)
                hits.append(event)
        if k == 1:
            require(not raw_hits, ('raw k=1 hit outside envelope filter', raw_hits))
        rows.append(
            dict(
                k=k,
                n=n,
                B=b,
                minimum_loss=cutoff,
                eligible_cuts=cutoff - b - 1,
                raw_hits=raw_hits,
                hits=local,
            )
        )
    require(
        any((h['k'] == 0 and h['t'] == 146 and (h['s'] == 65) for h in hits)),
        'seed disappeared',
    )
    result = dict(
        checked_k=[0, 511],
        sources_with_postbit_minimum_window=len(rows),
        eligible_cut_count=sum((r['eligible_cuts'] for r in rows)),
        hits=hits,
        rows=rows,
    )
    return result
