"""Exact finite checks for phase defects; no asymptotic inference."""

from __future__ import annotations

from .native import require

'Exact correction-discrepancy and valuation checks, with coalescence control.'
from fractions import Fraction as F

from .phase_coboundary import lift_digits, phase
from .phase_policy import pair, phase_words, pq


def v3(n):
    require(n, 'phase_defects: n')
    n = abs(n)
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def path(z, w):
    xs = [z]
    ds = []
    for k in w:
        y = pair(z, k)
        require(y is not None, 'phase_defects: y is not None')
        p, q = pq(k)
        ds.append(q * y - p * z)
        xs.append(y)
        z = y
    return (xs, ds)


def run():
    edge_count = 0
    for k in (1, 2):
        p, q = pq(k)
        e = 2 if k == 1 else 3
        for z in range(81):
            y = pair(z, k)
            if y is None:
                continue
            eta = q * y - p * z
            for gap in range(1, 82):
                yy = pair(z + gap, k)
                if yy is None:
                    continue
                require(yy > y, 'phase_defects: yy > y')
                deta = q * yy - p * (z + gap) - eta
                if deta:
                    require(
                        v3(gap) == v3(deta) < e,
                        'phase_defects: v3(gap) == v3(deta) < e',
                    )
                else:
                    require(
                        v3(gap) == e + v3(yy - y),
                        'phase_defects: v3(gap) == e + v3(yy - y)',
                    )
                edge_count += 1
    t = F(32, 27)
    w = []
    for _ in range(40):
        w.append(2 if t < F(9, 8) else 1)
        t = phase(t)
    zero = [0] * len(w)
    x = lift_digits(w, zero)
    xs, xd = path(x, w)
    families = []
    E = 0
    for j in range(len(w)):
        dd = zero.copy()
        dd[j] = 1
        y = lift_digits(w, dd)
        ys, yd = path(y, w)
        require(v3(y - x) == E, 'phase_defects: v3(y - x) == E')
        A = 0
        B = 0
        C = 0
        for k, dx, dy in zip(w, xd, yd):
            p, q = pq(k)
            C = p * C + (dy - dx) * 3**B
            A += 3 if k == 1 else 5
            B += 2 if k == 1 else 3
        require(
            3**B * (ys[-1] - xs[-1]) == 2**A * (y - x) + C,
            'phase_defects: 3 ** B * (ys[-1] - xs[-1]) == 2 ** A * (y - x) + C',
        )
        M = max((abs(b - a) for a, b in zip(xs, ys)))
        V = 0
        while 3 ** (V + 1) <= M:
            V += 1
        K = sum((a != b for a, b in zip(xd, yd)))
        require(
            2 * (len(w) - K) <= (K + 1) * V,
            'phase_defects: 2 * (len(w) - K) <= (K + 1) * V',
        )
        families.append(
            {
                'defect_index': j,
                'input_gap_v3': v3(y - x),
                'prefix_denominator_exponent': E,
            }
        )
        E += 2 if w[j] == 1 else 3
    cyclic = (1, 2, 1, 1, 2, 1)
    require(cyclic in phase_words(6), 'phase_defects: cyclic in phase_words(6)')
    zx, zd = path(9, cyclic)
    require(
        zx == [9, 8, 10, 9, 8, 10, 9], 'phase_defects: zx == [9, 8, 10, 9, 8, 10, 9]'
    )
    out = {
        'complete_one_step_checks': edge_count,
        'single_defect_families': families,
        'coalescing_comparison': {'word': list(cyclic), 'states': zx, 'offset': 3},
    }
    return out
