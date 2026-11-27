"""Exact coupled image lattice and complete primitive-direction lifts."""

from __future__ import annotations

import math
from fractions import Fraction

from flint import fmpz_mat

from .common import need
from .return_data import data, full_digit, int_kernel, integer_row, normalize, v2
from .return_pairs import normalized_pair, pair, report
from .return_shadow import pd_indices


def module(D, starts, m):
    L = normalize(D)
    p, n = D['p'], len(starts)
    rows = [[1] * n, [D['vals'][t] for t in starts]]
    transport = []
    for s in range(m + 2):
        C = [D['O'][t + s] - D['O'][t] for t in starts]
        Cp = [L['O'][t + s] - L['O'][t] for t in starts]
        O, Op = max(C), max(Cp)
        lam = [p ** (O - count) for count in C]
        corr = [
            Fraction(L['r'][t]) - Fraction(p) ** (Op - count) * L['r'][t + s]
            for t, count in zip(starts, C)
        ]
        transport.append((O, Op, lam, corr))
        if 0 < s <= m:
            rows.append([l * D['vals'][t + s] for l, t in zip(lam, starts)])
        if s:
            rows.append(integer_row(corr))
    K = int_kernel(rows, n)
    s = m + 1
    O, Op, lam, corr = transport[s]
    ss = [t + s for t in starts]
    image = [pair(D, ss, [ci * l for ci, l in zip(c, lam)])[:2] for c in K]
    return L, rows, K, image, transport


def check_lift(D, L, starts, m, c, target, scalar, transport):
    q, p, T = D.get('q', 2), D['p'], max(starts)
    z0 = D['vals'][0]
    initial = pair(D, starts, c)
    need(sum(c) == 0, 'balanced coefficient row of the coupled kernel')
    need(
        initial[0] != 0 and initial[2] == 0, 'nonzero source and seed-zero initial form'
    )
    gamma = [ci * p ** L['a'][t] for ci, t in zip(c, starts)]
    mu = sum(ci * L['r'][t] for ci, t in zip(c, starts))
    for s in range(m + 2):
        O, Op, lam, corr = transport[s]
        ss = [t + s for t in starts]
        R = pair(D, ss, [ci * l for ci, l in zip(c, lam)])
        lp = [p ** (Op - (L['O'][t + s] - L['O'][t])) for t in starts]
        N = normalized_pair(D, L, ss, [gi * l for gi, l in zip(gamma, lp)], mu)
        factor = Fraction(p) ** (Op - O)
        need(
            all(Fraction(n) == factor * r for n, r in zip(N, R)),
            'exact coupled full image',
        )
        need((R[2] == 0) == (s <= m), 'specified first firing')
    need(R[:2] == tuple(scalar * x for x in target), 'adjugate image lift')
    Rpt = report(*R, z0, T + m + 1, q)
    primitive = tuple(int(x) for x in Rpt['primitive'])
    sign = 1 if scalar > 0 else -1
    need(
        primitive == tuple(sign * x for x in target),
        'full content removes precisely the lift scalar',
    )
    Rpt['coefficients'] = [str(x) for x in c]
    Rpt['initial_source'] = str(initial[0])
    Rpt['lift_scalar'] = str(scalar)
    Rpt['coefficient_l1_bits'] = math.log2(sum(abs(x) for x in c))
    Rpt['normalized_l1_bits'] = math.log2(sum(abs(x) for x in gamma) + abs(mu))
    prefix_index = T + m + 1
    width = min(Rpt['precision'], prefix_index * int(math.log2(q)))
    ap, bp = primitive
    prefixP, prefixE = D['P'][prefix_index], D['E'][prefix_index]
    correction = prefixP * bp - ap * prefixE
    need(correction % 2**width == 0, 'odd multiple lies in the ordinary prefix lattice')
    Rpt['ordinary_prefix_comparison'] = dict(
        index=prefix_index,
        width=width,
        covers_full_precision=width == Rpt['precision'],
        odd_multiplier=str(prefixP),
        vertical_coefficient=str(correction // 2**width),
    )
    return Rpt


def run(D, starts, m):
    L, rows, K, im, transport = module(D, starts, m)
    rk = int(fmpz_mat(im).rank()) if im else 0
    out = dict(
        map=D['tag'],
        seed=D['seed'],
        m=m,
        starts=starts,
        constraint_rank=int(fmpz_mat(rows).rank()),
        kernel_rank=len(K),
        image_rank=rk,
    )
    if not rk:
        return out
    H = fmpz_mat(im).hnf()
    out['image_hnf'] = [[str(H[i, j]) for j in range(2)] for i in range(rk)]
    if rk != 2:
        out['primitive_image'] = [
            str(int(H[0, j]) // math.gcd(int(H[0, 0]), int(H[0, 1]))) for j in range(2)
        ]
        return out
    ij = next(
        (i, j)
        for i in range(len(im))
        for j in range(i + 1, len(im))
        if im[i][0] * im[j][1] != im[j][0] * im[i][1]
    )
    i, j = ij
    A, B = im[i]
    C, E = im[j]
    det = A * E - B * C
    z0 = D['vals'][0]
    k = z0.bit_length()
    target = (1, 2**k - z0)
    alpha = target[0] * E - target[1] * C
    beta = A * target[1] - B * target[0]
    c = [alpha * x + beta * y for x, y in zip(K[i], K[j])]
    # Reduce the coefficient vector before recording all unavoidable content.
    g = math.gcd(*c)
    c = [x // g for x in c]
    need(det % g == 0, 'primitive target forces coefficient gcd into scalar')
    out['target_lift'] = check_lift(D, L, starts, m, c, target, det // g, transport)
    out['target'] = target
    return out


def shallow_bank(D, m):
    pd = [t for t in pd_indices(D['vals']) if t <= 350 and v2(D['vals'][t]) <= 3]
    starts = pd[: 2 * m + 6]
    need(len(starts) == 2 * m + 6, 'enough shallow cuts')
    if D['tag'] == 'collatz':
        need(D['vals'][-1] in (2, 3), 'literal orbit reached the terminal cycle')
        need(
            all(3 * v2(D['vals'][t]) - 2 * t >= 3 - 2 * len(D['vals']) for t in starts),
            'every unseen terminal-cycle score is below each selected pd score',
        )
    return starts


def suite():
    out = []
    for tag, seed in [('collatz', 27), ('collatz', 77671), ('V', 27), ('quinary', 7)]:
        D = data(tag, seed, 1600)
        for m in (0, 2, 4, 8):
            rec = run(D, shallow_bank(D, m), m)
            if m >= 2:
                need(
                    rec['image_rank'] == 2,
                    'retained nontrivial coupled images have rank two',
                )
                need(
                    rec['target_lift']['ordinary_prefix_comparison'][
                        'covers_full_precision'
                    ],
                    'ordinary prefix covers the entire target precision',
                )
            out.append(rec)
    for D in (data('signed', 5, 100), data('signed', 17, 100), full_digit(100)):
        for m in (2, 4):
            out.append(run(D, list(range(2 * m + 6)), m))
    need(
        [r['image_rank'] for r in out[-6:]] == [1, 1, 2, 1, 2, 2],
        'signed-cycle and full-digit image-rank controls',
    )
    return out
