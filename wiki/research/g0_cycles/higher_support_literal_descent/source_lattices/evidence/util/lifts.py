"""Positive windows, finite-lap dyadic repair and complete affine replay."""

from __future__ import annotations

from fractions import Fraction as Q
from math import floor, gcd

from .arithmetic import literal
from .common import need, period, prefix


def verify_actual(w, v, m, b, B, c):
    K, A = (len(w), sum(w))
    need(len(v) == K and sum(v) == A, 'len(v) == K and sum(v) == A')
    S, H = (prefix(w), prefix(v))
    X, Y = (literal(w, m, b), literal(v, m, b))
    D = abs(2**A - m**K)
    need(min(B) >= 0 and max(B) > 0, 'min(B) >= 0 and max(B) > 0')
    q = X[0].denominator
    need(q % Y[0].denominator == 0, 'q % Y[0].denominator == 0')
    need(
        len({(j - c[j]) % K for j in range(K)}) == K,
        'len({(j - c[j]) % K for j in range(K)}) == K',
    )
    E = []
    span = max(c) - min(c)
    for j in range(K):
        U = Q(m) ** c[j] * Q(2) ** H(j - c[j])
        need(
            sum(B[t] * Q(2) ** S(j - t) for t in range(K)) == U,
            'sum((B[t] * Q(2) ** S(j - t) for t in range(K))) == U',
        )
        mean = sum(B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K)) / U
        correction = Q(0)
        for i in range(j - span + 1, j + span):
            sig = i - c[i % K]
            sigj = j - c[j]
            if i > j and sig < sigj:
                correction += Q(m) ** (sigj - sig - 1) * Q(2) ** (H(sig) - H(sigj))
            if i < j and sig > sigj:
                correction -= Q(m) ** (sigj - sig - 1) * Q(2) ** (H(sig) - H(sigj))
        need(
            Y[(j - c[j]) % K] == mean + b * correction,
            'Y[(j - c[j]) % K] == mean + b * correction',
        )
        E.append(correction)
    U = Q(m) ** c[0] * Q(2) ** H(-c[0])
    k = -c[0] % K
    alpha0 = sum(B[t] * Q(m) ** (-t) for t in range(K)) / U
    atom = next(t for t in range(K) if B[t] > 0)
    rho = Q(2**A, m**K)
    delta = B[atom] * Q(m) ** (-atom) * (rho - 1) / U
    L = 1
    while L * abs(delta) <= 2 * q:
        L *= 2
    lo, hi = sorted((L * alpha0, L * (alpha0 + delta)))
    Nx = X[0] * q
    Ny = Y[k] * q
    need(Nx.denominator == Ny.denominator == 1, 'Nx.denominator == Ny.denominator == 1')
    residue = L * Ny.numerator * pow(Nx.numerator, -1, q) % q if q > 1 else 0
    ai = residue + q * ((floor(lo) - residue) // q + 1)
    need(lo < ai < hi, 'lo < ai < hi')
    alpha = Q(ai, L)
    gamma = Y[k] - alpha * X[0]
    need(
        alpha.denominator & alpha.denominator - 1 == 0,
        'alpha.denominator & alpha.denominator - 1 == 0',
    )
    need(
        gamma.denominator & gamma.denominator - 1 == 0,
        'gamma.denominator & gamma.denominator - 1 == 0',
    )
    theta = (alpha - alpha0) / delta
    need(0 < theta < 1, '0 < theta < 1')
    atoms = {t: B[t] for t in range(K) if B[t] > 0}
    atoms[atom] = (1 - theta) * B[atom]
    atoms[atom + K] = theta * 2**A * B[atom]
    need(all(z > 0 for z in atoms.values()), 'all((z > 0 for z in atoms.values()))')
    need(
        sum((z * Q(m) ** (-t) for t, z in atoms.items())) / U == alpha,
        'sum((z * Q(m) ** (-t) for t, z in atoms.items())) / U == alpha',
    )
    for j in range(K):
        need(
            sum((z * Q(2) ** S(j - t) for t, z in atoms.items()))
            == Q(m) ** c[j] * Q(2) ** H(j - c[j]),
            'sum((z * Q(2) ** S(j - t) for t, z in atoms.items())) == Q(m) ** c[j] * Q(2) ** H(j - c[j])',
        )
        need(
            sum((z * Q(2) ** S(j - t) * X[(j - t) % K] for t, z in atoms.items()))
            == sum(B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K)),
            'sum((z * Q(2) ** S(j - t) * X[(j - t) % K] for t, z in atoms.items())) == sum((B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K)))',
        )
    initial = (alpha, gamma)
    for i in range(K):
        e = v[(k + i) % K]
        aa = alpha * Q(2) ** (w[i] - e)
        gg = (m * gamma + b * (1 - alpha)) / 2**e
        need(
            Q(m) * alpha / 2**e == aa * Q(m, 2 ** w[i]),
            'Q(m) * alpha / 2 ** e == aa * Q(m, 2 ** w[i])',
        )
        need(
            (m * gamma + b) / 2**e == aa * Q(b, 2 ** w[i]) + gg,
            '(m * gamma + b) / 2 ** e == aa * Q(b, 2 ** w[i]) + gg',
        )
        need(
            aa * X[(i + 1) % K] + gg == Y[(k + i + 1) % K],
            'aa * X[(i + 1) % K] + gg == Y[(k + i + 1) % K]',
        )
        alpha, gamma = (aa, gg)
    need((alpha, gamma) == initial, '(alpha, gamma) == initial')
    return dict(
        target=v,
        target_primitive=period(v),
        carries=c,
        B=list(map(str, B)),
        coefficient_local=all(gcd(z.denominator, D) == 1 for z in B),
        source_q=q,
        target_q=Y[0].denominator,
        source_max=str(max(map(abs, X))),
        target_max=str(max(map(abs, Y))),
        rank_down=(period(v), max(map(abs, Y))) < (period(w), max(map(abs, X))),
        E=list(map(str, E)),
        alpha=str(initial[0]),
        gamma=str(initial[1]),
        split_atom=atom,
        theta=str(theta),
        two_lap_atoms={str(t): str(z) for t, z in atoms.items()},
    )
