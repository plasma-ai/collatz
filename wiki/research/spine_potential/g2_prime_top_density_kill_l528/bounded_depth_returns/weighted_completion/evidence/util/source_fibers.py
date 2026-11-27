"""Fixed surviving source versus variable source on the same odd-next bank.

Every displayed pair is explicitly lifted, with all original innovations,
the original period, full gcd and the same fixed positive seed checked.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2

from util.finite_shadows import complete, need, v2
from util.selected_images import bank, dot


def verify(ob, starts, m, h, gamma):
    T = max(starts)
    k = [o - a for o, a in zip(ob['O'], ob['ell'])]
    omega = [max(k[t + s] - k[t] for t in starts) for s in range(m + 2)]
    rows = [
        [
            3 ** (omega[s] - k[t + s] + k[t])
            * (ob['z'][t + s] // 3 ** (ob['ell'][t + s] - h))
            for t in starts
        ]
        for s in range(m + 2)
    ]
    delta = [
        [
            2 * b - 3 ** (omega[s + 1] - omega[s]) * a
            for a, b in zip(rows[s], rows[s + 1])
        ]
        for s in range(m + 1)
    ]
    need(
        sum(gamma) == 0 and all(dot(gamma, r) == 0 for r in delta[:m]),
        'exact selector equations',
    )
    need(dot(gamma, delta[m]) % 2 == 1, 'odd-next on the same order')
    N = dot(gamma, rows[0])
    need(v2(N) == m, 'original period exact valuation')
    A = B = 0
    for g, t in zip(gamma, starts):
        J = ob['ell'][t] - h
        r = ob['z'][t] % 3**J
        A += g * 3 ** (ob['O'][t] - J) * 2 ** (T - t)
        need((ob['E'][t] - 2**t * r) % 3**J == 0, 'literal constant division')
        B += g * ((ob['E'][t] - 2**t * r) // 3**J) * 2 ** (T - t)
    need(A * ob['z'][0] + B == 2**T * N, 'whole fixed-seed pullback')
    content = gcd(A, B)
    a, b = (A // content, B // content)
    precision = v2(a * ob['z'][0] + b)
    height = abs(a) + abs(b)
    need(a != 0 and a * ob['z'][0] + b != 0, 'same-index source and evaluation survive')
    need(2**precision <= ob['z'][0] * height, 'whole primitive consumer')
    return dict(
        A=str(A),
        B=str(B),
        N=str(N),
        content=str(content),
        primitive=[str(a), str(b)],
        precision=precision,
        height=str(height),
        surplus=precision - log2(height),
        coefficient_l1=str(sum(map(abs, gamma))),
        gamma=list(map(str, gamma)),
    )


def run():
    ob = complete(27)
    k = [o - a for o, a in zip(ob['O'], ob['ell'])]
    starts = sorted(t for t in ob['pd'] if t < 40)
    T = max(starts)
    A0 = 3 ** k[T] - 3 ** k[starts[-2]] * 2 ** (T - starts[-2])
    need(A0 > 0 and A0 % 2 == 1, 'fixed adjacent-difference source is positive odd')
    out = []
    for m in (4, 8, 12, 16):
        meta = bank(ob, starts, m, 0)
        need(
            meta['image_rank'] == 2 and int(meta['d']) == 1 and (int(meta['a']) == 0),
            'diagonal selected source-value image',
        )
        c = int(meta['c'])
        need(
            c % 2 and A0 % c == 0,
            'fixed small base source belongs to the selected image',
        )
        lq, la = [list(map(int, g)) for g in meta['image_lifts']]
        fixed = [x + A0 // c * y for x, y in zip(lq, la)]
        fr = verify(ob, starts, m, 0, fixed)
        S = T + m
        eps = F((ob['z'][0] - 1) * A0, 2**S)
        need(eps < 1 and ob['z'][0] * A0 < 2**S, 'fixed-source positive branch')
        need(
            int(fr['height']) == 2**S - (ob['z'][0] - 1) * A0,
            'attained fixed-source ceiling',
        )
        qchecks = 0
        for q in range(-101, 102, 2):
            B = 2**S * q - ob['z'][0] * A0
            gg = gcd(A0, B)
            need(
                (abs(A0) + abs(B)) // gg >= int(fr['height']),
                'complete fixed-source height bound',
            )
            qchecks += 1
        f = 2**S // ob['z'][0]
        pool = [a for a in range(max(1, f - 3), f + 4) if a % 2]
        a = min(pool, key=lambda aa: abs(aa) + abs(2**S - ob['z'][0] * aa))
        b = 2**S - ob['z'][0] * a
        need(gcd(a, b) == 1, 'ordinary prefix pair is primitive')
        multiplier = c // gcd(c, a)
        free = [multiplier * x + multiplier * a // c * y for x, y in zip(lq, la)]
        rr = verify(ob, starts, m, 0, free)
        need(
            rr['primitive'] == [str(a), str(b)] and int(rr['content']) == multiplier,
            'odd saturation yields exactly the ordinary prefix pair',
        )
        need(
            rr['precision'] == S and int(rr['N']) == 2**m * multiplier,
            'source repair preserves odd-next and exact primitive precision',
        )
        out.append(
            dict(
                seed=27,
                starts=starts,
                m=m,
                S=S,
                source_step=str(c),
                fixed_source=str(A0),
                epsilon=str(eps),
                fixed=fr,
                fixed_odd_targets_checked=qchecks,
                variable=rr,
                minimal_odd_multiplier=str(multiplier),
            )
        )
    return out
