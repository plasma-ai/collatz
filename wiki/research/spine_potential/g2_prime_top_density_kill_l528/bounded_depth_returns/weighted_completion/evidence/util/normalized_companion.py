"""Actual same-seed pd companion: equal normalized windows, odd source.

The two compared original states and their first parities differ.  Their
common quotient/modified-clock code gives the fixed integer zero line.
Adding that line to an earlier odd-next class permits odd-saturated
ordinary prefix reconstruction, with the full multiplier removed.
"""

from __future__ import annotations

from math import gcd

from util.finite_shadows import complete, need
from util.selected_images import bank
from util.source_fibers import verify


def cycle_controls():
    out = []
    for p, sign, seed, length in ((3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 1, 5)):
        x = seed
        z = (p - 2) * x + sign
        z0 = z
        P, E = (1, 0)
        for t in range(length):
            if x % 2:
                x = (p * x + sign) // 2
                P, E = (p * P, p * E)
            else:
                x //= 2
                E += sign * 2**t
            z = (p - 2) * x + sign
            need(
                2 ** (t + 1) * z == P * z0 + E,
                'signed/quinary exact integral coordinate',
            )
        need(x == seed, 'literal positive cycle control closes')
        A, B = (P - 2**length, E)
        need(
            A % 2 and A * z0 + B == 0,
            'cycle companion has odd source and zero evaluation',
        )
        g = gcd(A, B)
        primitive = [A // g, B // g]
        if primitive[0] < 0:
            primitive = [-q for q in primitive]
        need(primitive == [1, -z0], 'same fixed-seed zero line on every control')
        out.append(
            dict(
                multiplier=p,
                sign=sign,
                seed=seed,
                period=length,
                integral_coordinate_seed=z0,
                primitive=primitive,
            )
        )
    return out


def run():
    ob = complete(27)
    z0 = ob['z'][0]
    m, h = (1, 0)
    old = sorted(t for t in ob['pd'] if t < 15)
    meta = bank(ob, old, m, h)
    need(int(meta['d']) == 1 and int(meta['a']) == 0, 'earlier odd-next class')
    base = list(map(int, meta['image_lifts'][0]))
    j, T = (27, 46)
    need(
        j in ob['pd'] and T in ob['pd'] and (max(old) < j),
        'later original global pd starts',
    )
    k = [o - a for o, a in zip(ob['O'], ob['ell'])]

    def code(t):
        return (
            tuple(ob['z'][t + s] // 3 ** ob['ell'][t + s] for s in range(m + 2)),
            tuple(k[t + s] - k[t] for s in range(m + 2)),
        )

    need(
        code(j) == code(T), 'identical complete normalized window and modified profile'
    )
    need(
        ob['z'][j] != ob['z'][T] and ob['xs'][j] % 2 != ob['xs'][T] % 2,
        'normalized repeat is not an original state or original parity repeat',
    )
    starts = sorted(t for t in ob['pd'] if min(old) <= t <= T)
    gamma0 = [base[old.index(t)] if t in old else 0 for t in starts]
    zeta = [int(t == T) - int(t == j) for t in starts]
    C = 3 ** k[T] - 3 ** k[j] * 2 ** (T - j)
    need(C % 2 and C != 0, 'latest endpoint gives a nonzero odd source')
    A = B = N = 0
    for g, t in zip(zeta, starts):
        J = ob['ell'][t]
        r = ob['z'][t] % 3**J
        A += g * 3 ** (ob['O'][t] - J) * 2 ** (T - t)
        B += g * ((ob['E'][t] - 2**t * r) // 3**J) * 2 ** (T - t)
        N += g * (ob['z'][t] // 3**J)
    need(
        (C, -z0 * C, 0) == (A, B, N),
        'companion is exactly the nonzero fixed-seed zero-evaluation line',
    )
    omega = [max(k[t + s] - k[t] for t in starts) for s in range(m + 2)]
    rows = [
        [
            3 ** (omega[s] - k[t + s] + k[t])
            * (ob['z'][t + s] // 3 ** ob['ell'][t + s])
            for t in starts
        ]
        for s in range(m + 2)
    ]
    need(
        all(sum((g * v for g, v in zip(zeta, row))) == 0 for row in rows),
        'zero-value companion preserves every selector row including next parity',
    )
    S = T + m
    f = 2**S // z0
    a = min(
        (q for q in range(f - 3, f + 4) if q % 2),
        key=lambda q: abs(q) + abs(2**S - z0 * q),
    )
    b = 2**S - z0 * a
    multiplier = abs(C) // gcd(C, a)
    zeta_coefficient = multiplier * a // C
    gamma = [multiplier * g + zeta_coefficient * z for g, z in zip(gamma0, zeta)]
    report = verify(ob, starts, m, h, gamma)
    need(
        report['primitive'] == [str(a), str(b)]
        and int(report['content']) == multiplier,
        'complete odd content leaves the ordinary prefix pair',
    )
    need(report['precision'] == S, 'no selected precision was lost')
    out = dict(
        seed=27,
        m=m,
        h=h,
        old_starts=old,
        all_starts=starts,
        companion_starts=[j, T],
        original_states=[ob['z'][j], ob['z'][T]],
        original_parities=[[ob['xs'][t + s] % 2 for s in range(m + 2)] for t in (j, T)],
        normalized_code=[list(v) for v in code(j)],
        source=str(C),
        zero_pair=[str(C), str(-z0 * C)],
        zero_pair_primitive=[1, -z0],
        odd_determinant=str(C),
        minimal_odd_multiplier=str(multiplier),
        certificate=report,
        cycle_controls=cycle_controls(),
    )
    return out
