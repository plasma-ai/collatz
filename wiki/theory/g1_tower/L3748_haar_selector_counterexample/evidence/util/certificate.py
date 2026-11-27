"""Validated Haar counterexample for the full common-outer selector.

All candidate numbers from numpy are treated as exact binary rationals.
Arb checks their spectral-factor residual, stability, and the residual of
their truncated inverse. Neither numerical roots nor an omitted tail are
premises. The owning proof gives the residual and quadrature inequalities.
"""

import numpy as np
from flint import acb, arb, ctx


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def ball(z):
    return acb(float(z.real), float(z.imag))


def norm2(z):
    return z.real * z.real + z.imag * z.imag


def stable(coefs):
    """Schur recursion: the polynomial has no zeros in the closed disk."""
    p = coefs[:]
    while len(p) > 1:
        if not norm2(p[-1]) < norm2(p[0]):
            return False
        first, last = p[0].conjugate(), p[-1]
        p = [first * p[j] - last * p[-1 - j].conjugate() for j in range(len(p) - 1)]
    return norm2(p[0]) > 0


def candidate(k, Q, J):
    u = np.exp(2j * np.pi * k / Q)
    f = np.array([u**e for e in [0, 3, -1, -3]])
    g = np.array([u**e for e in [0, 9, -3, -9]])
    w = np.array(
        [9] + [np.vdot(f[:-r], f[r:]) + np.vdot(g[:-r], g[r:]) for r in range(1, 4)]
    )
    degree = 3
    while abs(w[degree]) < 1e-10:
        degree -= 1
    laurent = np.concatenate((np.conjugate(w[1 : degree + 1][::-1]), w[: degree + 1]))
    roots = np.roots(laurent[::-1])
    outside = roots[abs(roots) > 1]
    require(len(outside) == degree, "numerical candidate has wrong root count")
    beta = np.array([1 + 0j])
    for root in outside:
        beta = np.convolve(beta, [1, -1 / root])
    B = np.zeros(4, complex)
    B[: degree + 1] = beta * np.sqrt(9 / np.vdot(beta, beta).real)
    H = np.zeros(J, complex)
    H[0] = 1 / B[0]
    for j in range(1, J):
        H[j] = -sum(B[r] * H[j - r] for r in range(1, min(3, j) + 1)) / B[0]
    return B, H


def certified_node(k, Q, J, delta, residual_limit):
    Bn, Hn = candidate(k, Q, J)
    B = [ball(z) for z in Bn]
    H = [ball(z) for z in Hn]
    theta = 2 * arb.pi() * k / Q
    u = acb(0, theta).exp()
    f = [u**e for e in [0, 3, -1, -3]]
    g = [u**e for e in [0, 9, -3, -9]]
    w = [acb(9)] + [
        sum(
            f[j + r] * f[j].conjugate() + g[j + r] * g[j].conjugate()
            for j in range(4 - r)
        )
        for r in range(1, 4)
    ]
    errors = [
        w[r] - sum(B[j + r] * B[j].conjugate() for j in range(4 - r)) for r in range(4)
    ]
    factor_error = abs(errors[0]) + 2 * sum(abs(z) for z in errors[1:])
    require(factor_error < delta, (k, "factor", str(factor_error)))
    require(B[0].real > 0 and B[0].imag == 0, (k, "positive initial value"))
    require(stable(B), (k, "stability"))
    residual_sq = arb(0)
    energy = arb(0)
    for j in range(J + 3):
        bh = acb(0)
        q = acb(0)
        v = acb(0)
        for r in range(4):
            if 0 <= j - r < J:
                bh += B[r] * H[j - r]
                q += f[r] * H[j - r]
                v += g[r] * H[j - r]
        if j == 0:
            bh -= 1
        residual_sq += norm2(bh)
        # Actual source: 5,8,4,2,1,2,1,... . Every terminal row is retained.
        sign = -((-1) ** j) + (2 if j == 2 else 0)
        energy += sign * (norm2(q) - norm2(v)) / 2
    require(residual_sq < residual_limit**2, (k, "inverse", str(residual_sq)))
    return energy, factor_error, residual_sq


def certify():
    """Recompute all candidate obligations and return rigorous enclosures."""
    ctx.prec = 96
    Q, J = 32768, 160
    require(Q > 0 and Q % 2 == 0 and J >= 4, "invalid quadrature or polynomial size")
    delta = arb(1) / 10**10
    residual_limit = arb(1) / 10**10
    total = arb(0)
    max_factor = arb(0)
    max_residual = arb(0)
    # Conjugation symmetry permits half the equally spaced circle nodes.
    for k in range(Q // 2 + 1):
        energy, factor_error, residual_sq = certified_node(
            k, Q, J, delta, residual_limit
        )
        weight = 1 if k in [0, Q // 2] else 2
        total += weight * energy / Q
        if factor_error.upper() > max_factor.upper():
            max_factor = factor_error
        if residual_sq.upper() > max_residual.upper():
            max_residual = residual_sq
    # ||b-H||_2 <= 2 sqrt(delta)+2 residual_limit, including the full tail.
    bh_error = 2 * delta.sqrt() + 2 * residual_limit
    q_error = 4 * bh_error
    energy_error = 2 * q_error + q_error**2
    # The owning proof derives these bounds from differentiating log W.
    h1 = arb(490).sqrt()
    h2 = 3 * 490 + arb(29602).sqrt()
    b2 = arb(7) * 490 / 4 + h2
    q1, v1 = 4 * h1 + 7, 4 * h1 + 21
    q2, v2 = 4 * b2 + 14 * h1 + 19, 4 * b2 + 42 * h1 + 171
    derivative_bound = q1 * q1 + v1 * v1 + q2 + v2
    require(derivative_bound < 45000, "second derivative bound")
    quadrature_error = 45000 * arb.pi() ** 2 / (3 * Q**2)
    lower = total - energy_error - quadrature_error
    upper = total + energy_error + quadrature_error
    return {
        "average": total,
        "lower": lower,
        "upper": upper,
        "factor": max_factor,
        "inverse_sq": max_residual,
        "energy_error": energy_error,
        "quadrature_error": quadrature_error,
        "derivative_bound": derivative_bound,
        "nodes": Q // 2 + 1,
    }
