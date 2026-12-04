"""Test structural bounds, reciprocal endpoints, and a native two-end decoder."""

from __future__ import annotations

import numpy as np
from util.core import require as req


def translation(z):
    H = z['hi'] - z['lo'] + 1
    L = next(d for d, p in enumerate(z['ps']) if (1 << p) > H)
    R = next(d for d, q in enumerate(reversed(z['qs'])) if 3**q > H)
    g = (1 << z['ps'][L]) * 3 ** z['qs'][-R - 1]
    ds = []
    inv = pow(z['D'], -1, g)
    for i in list(range(L)) + list(range(len(z['ids']) - R, len(z['ids']))):
        ds.append((-pow(2, z['ps'][i], g) * pow(3, z['qs'][i], g) * inv) % g)
    req(g < 1 << 62, 'exact uint64 sums do not overflow')
    points = np.array([0], dtype=np.uint64)
    for d in ds:
        points = np.concatenate((points, (points + np.uint64(d)) % np.uint64(g)))
    points.sort()
    req(len(np.unique(points)) == len(points), 'joint CRT pattern injection')
    twice = np.concatenate((points, points + np.uint64(g)))
    counts = np.searchsorted(twice, points + np.uint64(H), side='left') - np.arange(
        len(points)
    )
    ix = int(counts.argmax())
    return dict(
        r=z['r'],
        A=z['A'],
        width=H,
        end_bits=L + R,
        points=len(points),
        modulus=str(g),
        mean=len(points) * H / g,
        max_translated_window=int(counts[ix]),
        first_extremal_start=int(points[ix]),
        extremal_points=[int(x) for x in twice[ix : ix + counts[ix]]],
    )


def native_decode(r, A, M, n, low, high):
    out = set()
    tags = {}
    t = A - r
    for h in range(low + (1 - low % 2), high + 1, 2):
        for q in range(r):
            for s0 in range(1 + int(0 < q < t)):
                x = h
                S = 0
                forward = False
                for i in range(1, M + 2):
                    v = 3 * x + 1
                    a = (v & -v).bit_length() - 1
                    S += a
                    x = v >> a
                    p = (q + i * A) // r
                    if S >= M:
                        forward = p + s0 >= M
                        break
                    s = p + s0 - S
                    if s not in (0, 1) or (s and not 0 < (q + i * A) % r < t):
                        break
                if not forward:
                    continue
                x = h
                current_s = s0
                backward = True
                for k in range(1, n + 1):
                    prev = (q - k * A) % r
                    b = (q - (k - 1) * A) // r - (q - k * A) // r
                    candidates = []
                    for s in range(1 + int(0 < prev < t)):
                        a = b + s - current_s
                        if a >= 1 and ((1 << a) * x - 1) % 3 == 0:
                            y = ((1 << a) * x - 1) // 3
                            if y > 0 and y % 2:
                                candidates.append((s, y))
                    req(len(candidates) <= 1, 'one backward level parity can be native')
                    if not candidates:
                        backward = False
                        break
                    current_s, x = candidates[0]
                if backward:
                    out.add(h)
                    tags.setdefault(h, []).append((q, s0))
    return out, tags
