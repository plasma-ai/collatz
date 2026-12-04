from checks import require

"""Farey transport audit, literal vector costs, and small-order prime first test."""
from math import gcd
from depth import source


def audit(w, p=3, offset=1):
    K, A = (len(w), sum(w))
    if gcd(K, A) != 1 or K < 2:
        return None
    D, rho = source(w, p, offset)
    M = abs(D)
    if M <= 1:
        return None
    Kp = -pow(A, -1, K) % K
    Ap = (1 + Kp * A) // K
    Dp = 2**Ap - p**Kp
    require(gcd(D, Dp) == 1, 'gcd(D, Dp) == 1')
    omega = pow(2, Ap, M) * pow(p, -Kp, M) % M
    require(
        pow(omega, K, M) == 2 % M and pow(omega, A, M) == p % M,
        'pow(omega, K, M) == 2 % M and pow(omega, A, M) == p % M',
    )
    prefix = 0
    n = []
    for i, e in enumerate(w):
        n.append(K * prefix - A * i)
        prefix += e
    lo = min(n)
    anchor = n.index(lo)
    levels = {(v - lo) % K: (v - lo) // K for v in n}
    require(len(levels) == K, 'len(levels) == K')
    coeff = [
        2 ** (levels[r - 1] if r else levels[K - 1] + 1) - 2 ** levels[r]
        for r in range(K)
    ]
    J = sum((c * pow(omega, r, M) for r, c in enumerate(coeff))) % M
    require(
        (Dp * rho[anchor] - offset * pow(p, K + Kp - 1, M) * J) % M == 0,
        '(Dp * rho[anchor] - offset * pow(p, K + Kp - 1, M) * J) % M == 0',
    )
    require((J == 0) == (rho[0] % M == 0), '(J == 0) == (rho[0] % M == 0)')
    require(
        (rho[0] - offset * pow(p, K - 1, M) * sum((pow(omega, v, M) for v in n))) % M
        == 0,
        '(rho[0] - offset * pow(p, K - 1, M) * sum((pow(omega, v, M) for v in n))) % M == 0',
    )
    return (D, rho, anchor, Dp, J, coeff, omega)


def christoffel(K, A):
    S = [-(-i * A // K) for i in range(K + 1)]
    return tuple((b - a for a, b in zip(S, S[1:])))
