"""Complete raw, aligned and normalized pairs, including all residues."""

from __future__ import annotations

import math
from fractions import Fraction

from .common import need
from .return_data import data, full_digit, normalize, v2
from .return_shadow import pd_indices


def pair(D, starts, coeffs, const=0):
    q = D.get('q', 2)
    T = max(starts)
    A = sum(c * D['P'][t] * q ** (T - t) for c, t in zip(coeffs, starts))
    B = sum(c * D['E'][t] * q ** (T - t) for c, t in zip(coeffs, starts)) + const * q**T
    N = sum(c * D['vals'][t] for c, t in zip(coeffs, starts)) + const
    need(A * D['vals'][0] + B == q**T * N, 'complete raw pair')
    return A, B, N


def normalized_pair(D, L, starts, coeffs, const=0):
    p, q = D['p'], D.get('q', 2)
    T = max(starts)
    A = sum(
        c * (D['P'][t] // p ** L['a'][t]) * q ** (T - t) for c, t in zip(coeffs, starts)
    )
    B = (
        sum(
            c * ((D['E'][t] - q**t * L['r'][t]) // p ** L['a'][t]) * q ** (T - t)
            for c, t in zip(coeffs, starts)
        )
        + const * q**T
    )
    N = sum(c * L['u'][t] for c, t in zip(coeffs, starts)) + const
    need(A * D['vals'][0] + B == q**T * N, 'complete normalized pair')
    return A, B, N


def report(A, B, N, z0, T, q=2):
    need(A * z0 + B == q**T * N, 'reported pair retains same fixed seed')
    g = math.gcd(A, B)
    if g == 0:
        return dict(pair=[str(A), str(B)], value=str(N), zero_polynomial=True)
    ap, bp = A // g, B // g
    out = dict(
        pair=[str(A), str(B)],
        value=str(N),
        content=str(g),
        odd_content=str(g // 2 ** v2(g)),
        primitive=[str(ap), str(bp)],
    )
    if N:
        ev = ap * z0 + bp
        prec = v2(ev)
        h = abs(ap) + abs(bp)
        need(2**prec <= z0 * h, 'same-index primitive consumer')
        out.update(
            precision=prec,
            height=str(h),
            surplus=prec - math.log2(h),
            primitive_odd=str(abs(ev) // 2**prec),
        )
    return out


def compare(D, starts, c):
    p, q, z0 = D['p'], D.get('q', 2), D['vals'][0]
    L = normalize(D)
    T = max(starts)
    raw0 = pair(D, starts, c)
    need(raw0[2] == 0, 'balanced initial value')
    gamma = [ci * p ** L['a'][t] for ci, t in zip(c, starts)]
    mu = sum(ci * L['r'][t] for ci, t in zip(c, starts))
    need(
        normalized_pair(D, L, starts, gamma, mu) == raw0,
        'matched initial residue correction preserves entire pair',
    )
    rows = []
    first_raw = first_aligned = first_normalized = None
    prev = None
    for s in range(9):
        ss = [t + s for t in starts]
        C = [D['O'][t + s] - D['O'][t] for t in starts]
        Cp = [L['O'][t + s] - L['O'][t] for t in starts]
        Om, Op = max(C), max(Cp)
        lam = [p ** (Om - ci) for ci in C]
        lamp = [p ** (Op - ci) for ci in Cp]
        raw = pair(D, ss, c)
        aligned = pair(D, ss, [ci * l for ci, l in zip(c, lam)])
        normal = normalized_pair(D, L, ss, [gi * l for gi, l in zip(gamma, lamp)], mu)
        factor = Fraction(p) ** (Op - Om)
        correction = mu - sum(
            Fraction(ci) * Fraction(p) ** (Op - count) * L['r'][t + s]
            for ci, t, count in zip(c, starts, C)
        )
        need(normal[0] == factor * aligned[0], 'normalized homogeneous direction')
        need(
            normal[1] == factor * aligned[1] + q ** (T + s) * correction,
            'full residue correction is the entire difference',
        )
        need(
            normal[2] == factor * aligned[2] + correction,
            'residue correction evaluation identity',
        )
        # Re-matching at the new time recovers the unchanged raw form.
        gm = [ci * p ** L['a'][t] for ci, t in zip(c, ss)]
        mm = sum(ci * L['r'][t] for ci, t in zip(c, ss))
        need(
            normalized_pair(D, L, ss, gm, mm) == raw,
            'matched adaptive correction exactly preserves the raw primitive image',
        )
        # The genuinely new vector at levels a+1 must pay its altered digits.
        H = dict(L, a=L['a'][:], r=L['r'][:], u=L['u'][:])
        if all(L['a'][t] + 1 <= D['O'][t] for t in ss):
            for t in ss:
                H['a'][t] += 1
                M = p ** H['a'][t]
                H['r'][t] = D['vals'][t] % M
                H['u'][t] = D['vals'][t] // M
            gm2 = [ci * p ** H['a'][t] for ci, t in zip(c, ss)]
            mm2 = sum(ci * H['r'][t] for ci, t in zip(c, ss))
            need(
                normalized_pair(D, H, ss, gm2, mm2) == raw,
                'adjacent-level matching preserves full pair and content',
            )
        for name, N in [
            ('raw', raw[2]),
            ('aligned', aligned[2]),
            ('normalized', normal[2]),
        ]:
            if N and name == 'raw' and first_raw is None:
                first_raw = s
            if N and name == 'aligned' and first_aligned is None:
                first_aligned = s
            if N and name == 'normalized' and first_normalized is None:
                first_normalized = s
        if prev is not None:
            An, Bn, Nn = normal
            Ap, Bp, Np, Oprev = prev
            delta = q * Nn - p ** (Op - Oprev) * Np
            need(
                An == p ** (Op - Oprev) * Ap
                and Bn == p ** (Op - Oprev) * Bp + q ** (T + s - 1) * delta,
                'consecutive failed shifts differ by the exact constant defect',
            )
        prev = (*normal, Op)
        rows.append(
            dict(
                s=s,
                factor=str(factor),
                residue_correction=str(correction),
                raw=report(*raw, z0, T + s, q),
                aligned=report(*aligned, z0, T + s, q),
                normalized=report(*normal, z0, T + s, q),
            )
        )
    return dict(
        map=D['tag'],
        seed=D['seed'],
        z0=z0,
        starts=starts,
        coefficients=c,
        initial_levels=[L['a'][t] for t in starts],
        initial_residues=[L['r'][t] for t in starts],
        normalized_coefficients=[str(x) for x in gamma],
        normalized_constant=str(mu),
        first_failures=[first_raw, first_aligned, first_normalized],
        shifts=rows,
    )


def run():
    pd_control = data('collatz', 27, 150)
    need(
        pd_control['vals'][-1] in (2, 3), 'pd counterexample reaches the terminal cycle'
    )
    need(
        [v2(pd_control['vals'][t]) for t in (37, 43, 46)] == [2, 2, 0],
        'original depths of the residue-correction counterexample',
    )
    need(
        all(t in pd_indices(pd_control['vals']) for t in (37, 43, 46)),
        'all three cuts dominate the entire computed future',
    )
    need(
        all(
            3 * v2(pd_control['vals'][t]) - 2 * t >= 3 - 2 * len(pd_control['vals'])
            for t in (37, 43, 46)
        ),
        'unseen terminal-cycle depths cannot violate pd',
    )
    out = [
        compare(data('collatz', 77671, 150), [3, 4, 20], [-85962370, 85831299, 131071]),
        compare(pd_control, [37, 43, 46], [-257, 689, -432]),
    ]
    raw = out[0]['shifts'][1]['raw']
    need(
        raw['value'] == '22534390577725' and raw['content'] == '22534390577725',
        'complete first-shift fixture',
    )
    need(
        raw['primitive'] == ['27', '8'] and raw['precision'] == 21,
        'first-shift primitive prefix plus one',
    )
    need(
        out[0]['shifts'][2]['residue_correction'] == '-47840915',
        'nonzero later residue correction',
    )
    need(
        out[1]['shifts'][1]['residue_correction'] == '28107',
        'shallow pd cuts do not cancel the residue correction',
    )
    for D in (
        data('V', 27, 150),
        data('quinary', 7, 150),
        data('signed', 5, 150),
        data('signed', 17, 150),
        full_digit(150),
    ):
        starts = [0, 1, 2] if D['tag'] == 'signed' else [3, 4, 6]
        v = [D['vals'][t] for t in starts]
        c = [v[1] - v[2], v[2] - v[0], v[0] - v[1]]
        g = math.gcd(*c)
        out.append(compare(D, starts, [x // g for x in c]))
    for rec in out:
        for row in rec['shifts']:
            for kind in ('raw', 'aligned', 'normalized'):
                image = row[kind]
                if image.get('precision') is not None and image['primitive'][0] == '0':
                    need(
                        abs(int(image['primitive'][1])) == 1
                        and image['precision'] == 0,
                        'source-free primitive constants have no precision',
                    )
    return out
