"""Replay selected exact witnesses; no discovery scan is evidence."""

from __future__ import annotations

from fractions import Fraction as Q

from .checks import require
from .local_limits import vp
from .nested_banks import actual_trace, data


def witnesses():
    h, pd = actual_trace(28)
    rows = []
    for ts, expected in [([5, 6, 9], Q(-81, 128)), ([5, 11, 15], Q(8343, 8192))]:
        require(set(ts).issubset(pd), 'globally shallow-pd curvature cuts')
        z = [h[0][t] for t in ts]
        P = [Q(h[2][t], 2**t) for t in ts]
        require(z[0] < z[1] < z[2], 'increasing curvature values')
        det = (z[1] - z[0]) * (P[2] - P[0]) - (z[2] - z[0]) * (P[1] - P[0])
        require(det == expected, 'exact opposite affine curvature')
        rows.append(dict(cuts=ts, values=z, determinant=det))
    ts = [5, 45, 63]
    require(set(ts).issubset(pd), 'globally shallow-pd triple cuts')
    require(
        vp(h[0][ts[0]] - h[0][ts[1]], 2) < vp(h[0][ts[1]] - h[0][ts[2]], 2),
        'increasing contacts in the triple witness',
    )
    row = data(h, ts)
    ratio = Q(row['d'], h[2][ts[0]] * 2 ** (ts[-1] - ts[0]))
    require(
        ratio == Q(79039792883235371887, 288230376151711744),
        'exact normalized triple generator',
    )
    require(ratio > 274, 'triple exceeds the proposed 3**V bound at V=3')
    return dict(curvature=rows, triple=dict(cuts=ts, ratio=ratio))
