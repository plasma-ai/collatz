"""Bounded odd-position distances at full new-factor collisions."""

from collections import defaultdict

from .core import numerical_set
from .rounding import positions


def run(p, k):
    H = 2**p + 3**k
    groups = defaultdict(list)
    for s, w in numerical_set(p, k).items():
        if w[0] == "1":
            groups[s % H].append((s, w))
    rows = []
    for group in groups.values():
        for i, (s, u) in enumerate(group):
            for t, v in group[i + 1 :]:
                pu, pv = (positions(u), positions(v))
                distance = max((abs(a - b) for a, b in zip(pu, pv)))
                rows.append(
                    dict(
                        u=u,
                        v=v,
                        Su=s,
                        Sv=t,
                        quotient=(s - t) // H,
                        distance=distance,
                        positions_u=pu,
                        positions_v=pv,
                    )
                )
    rows.sort(key=lambda r: r["distance"])
    return dict(
        p=p,
        k=k,
        H=H,
        collisions=len(rows),
        distance_one=sum(r["distance"] <= 1 for r in rows),
        first=rows[:3],
    )
