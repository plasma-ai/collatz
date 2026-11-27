"""Exact inhomogeneous phase deconvolution and its integer denominator cost.

Ideal phase columns are not asserted to be an integer Collatz orbit. The V
comparison below uses one actual seed and divides all numerical content.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need
from .return_data import data, normalize
from .return_pairs import normalized_pair, report
from .source_phase import phase


def logfloor3(x):
    k = 0
    while Q(3) ** (k + 1) <= x:
        k += 1
    while Q(3) ** k > x:
        k -= 1
    return k


def value(R, y, x):
    w = y * x
    return math.floor(R * w) if w < 3 else 3 * math.floor(R * w / 3)


def ideal_case(R, N, z0=28):
    n = N - 1
    x0 = 2 / R
    KK = [logfloor3(x0 * 2**j) for j in range(N)]
    xx = [x0 * Q(2**j, 3 ** KK[j]) for j in range(N)]
    need(all(1 <= x < 3 for x in xx), 'source_inverse: all((1 <= x < 3 for x in xx))')
    L = 3 ** (N - KK[-1])
    gamma = [(-1) ** j * 3 ** (n - KK[-1] - j + KK[j]) for j in range(N)]
    need(math.gcd(*gamma) == 1, 'source_inverse: math.gcd(*gamma) == 1')
    C = Q(z0 - 1) / (R - 1)
    xi = R * C
    S = sum((g * x / C for g, x in zip(gamma, xx)))
    need(
        Q(2 * L, 5) / xi * (1 - Q(-2, 3) ** N) == S,
        'source_inverse: S == Q(2 * L, 5) / xi * (1 - Q(-2, 3) ** N)',
    )
    sig = (-1) ** N
    K0 = logfloor3(Q(2**N)) - KK[-1]
    target = (L - sig * 3**K0) // 2
    need(
        2 * target == L - sig * 3**K0, 'source_inverse: 2 * target == L - sig * 3 ** K0'
    )
    checks = []
    for s in range(N + 2):
        y, _ = phase(s)
        left = sum((g * value(R, y, x) for g, x in zip(gamma, xx)))
        kk = logfloor3(y * 2**N) - KK[-1]
        need(
            2 * left == L - sig * 3**kk, 'source_inverse: 2 * left == L - sig * 3 ** kk'
        )
        diff = left - target
        if s < N:
            need(diff == 0, 'source_inverse: diff == 0')
        if s == N:
            need(abs(diff) in (1, 3), 'source_inverse: abs(diff) in (1, 3)')
            source = y * S
            ratio = Q(abs(diff)) / (abs(source) + abs(diff - z0 * source))
            need(
                ratio <= Q(abs(diff)) / abs(source),
                'source_inverse: ratio <= Q(abs(diff)) / abs(source)',
            )
            checks.append(
                dict(
                    first=N,
                    value=diff,
                    source=str(source),
                    cofactor_one_ratio=str(ratio),
                    log2_ratio=math.log2(float(ratio)),
                )
            )
    for y in [Q(1), Q(11, 10), Q(3, 2), Q(9, 4), Q(299, 100)]:
        left = sum((g * value(R, y, x) for g, x in zip(gamma, xx)))
        kk = logfloor3(y * 2**N) - KK[-1]
        need(
            2 * left == L - sig * 3**kk, 'source_inverse: 2 * left == L - sig * 3 ** kk'
        )
    return dict(
        R=str(R),
        N=N,
        L=str(L),
        l1=str(sum(map(abs, gamma))),
        source=str(S),
        target=str(target),
        first=checks[0],
        coefficient_bits=max(abs(g).bit_length() for g in gamma),
    )


def actual_V(N):
    D = data('V', 1, 1600)
    L = normalize(D)
    for T in range(max(40, N), 1400 - N):
        starts = [T - j for j in range(N)]
        KK = [L['O'][T] - L['O'][t] for t in starts]
        n = N - 1
        gamma = [(-1) ** j * 3 ** (n - KK[-1] - j + KK[j]) for j in range(N)]
        need(math.gcd(*gamma) == 1, 'source_inverse: math.gcd(*gamma) == 1')
        mu = -sum((g * L['u'][t] for g, t in zip(gamma, starts)))
        good = True
        first = None
        for s in range(1, N + 1):
            counts = [L['O'][t + s] - L['O'][t] for t in starts]
            _, M = phase(s)
            if any(c > M for c in counts):
                good = False
                break
            gg = [g * 3 ** (M - c) for g, c in zip(gamma, counts)]
            val = sum((g * L['u'][t + s] for g, t in zip(gg, starts))) + mu
            if s < N and val:
                good = False
                break
            if s == N:
                if abs(val) not in (1, 3):
                    good = False
                    break
                F = normalized_pair(D, L, [t + s for t in starts], gg, mu)
                first = report(*F, D['vals'][0], T + s)
        if good:
            A0, B0, N0 = normalized_pair(D, L, starts, gamma, mu)
            need(N0 == 0 and A0, 'source_inverse: N0 == 0 and A0')
            return dict(
                N=N,
                T=T,
                starts=starts,
                coefficients=list(map(str, gamma)),
                constant=str(mu),
                l1=str(sum(map(abs, gamma))),
                source=str(Q(A0, 2**T)),
                first=first,
            )
    return dict(N=N, no_bank_in_finite_horizon=True)


def run():
    out = dict(
        ideal=[ideal_case(Q(6, 5), N) for N in (2, 8, 65, 485)],
        actual=[actual_V(N) for N in (2, 8, 65)],
    )
    R, y, x = (Q(6, 5), Q(9, 4), Q(5, 3))
    quinary_value = (
        math.floor(R * x * y) if x * y < 5 else 5 * math.floor(R * x * y / 5)
    )
    need(
        quinary_value == 4 and value(R, y, x) == 3,
        'source_inverse: quinary_value == 4 and value(R, y, x) == 3',
    )
    out['changed_multiplier_control'] = dict(
        R=str(R),
        y=str(y),
        x=str(x),
        ternary_value=3,
        quinary_value=4,
        scope='The ternary two-jump identity is not imported into the five-fold phase code.',
    )
    return out
