"""Necessary two-theta Pade conditions, exact over a stated prime.

The shifted polynomial row reduction is unimodular.  A zero admissible
dimension therefore certifies injectivity of the rational coefficient
matrix: reduction at a good prime can only lower its rank.
This tests necessary conditions, not source-image sufficiency.
"""

from __future__ import annotations

from flint import nmod_mat, nmod_poly

PRIME = 1000000007
WEIGHTS = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def theta(a, order, s):
    coeffs = [0] * order
    n = 0
    while n * (n - 1) // 2 < order:
        k = n * (n - 1) // 2
        carry, e = divmod(26 * k + (295 - 20 * s) * n, 20)
        require(e in WEIGHTS, 'theta support')
        c = WEIGHTS[e] * pow(2, carry, PRIME) % PRIME
        c = c * pow(pow(a, k + (11 - s) * n, PRIME), -1, PRIME) % PRIME
        coeffs[k] = (coeffs[k] + c) % PRIME
        n += 1
    return nmod_poly(coeffs, PRIME)


def run(h, a, d, ell):
    m, D = 18 * h // 5, h // 6
    k0 = m + h + 1
    kap = k0 * (k0 - 1) // 2 - h * (h + 1) - (D + 1) ** 2
    z = D + 1
    J = (m + z) * (m + z - 1) // 2 + (h - z) * (h - z + 1)
    B = J + d
    require(B < kap, 'nonempty necessary zero interval')
    phi = [theta(a, kap, s) for s in range(2)]
    zero = nmod_poly([], PRIME)
    one = nmod_poly([1], PRIME)
    uk = one.left_shift(kap)
    rows = [[one, *phi], [zero, uk, zero], [zero, zero, uk]]
    shift = [B - ell, 0, 0]

    def lead(row):
        return max((p.degree() + shift[i], i) for i, p in enumerate(row) if p)

    basis = [None] * 3
    reductions = 0
    for row in rows:
        while True:
            deg, pos = lead(row)
            if basis[pos] is None:
                basis[pos] = row
                break
            old = basis[pos]
            if deg < lead(old)[0]:
                basis[pos], row = row, old
                old = basis[pos]
            previous = lead(row)
            quotient, _ = divmod(row[pos], old[pos])
            row = [p - quotient * q for p, q in zip(row, old)]
            require(any(row), 'independent basis row')
            require(lead(row) < previous, 'strict shifted leading-term decrease')
            reductions += 1
    require(all(row is not None for row in basis), 'full module basis')
    for row in basis:
        for s in range(2):
            require(
                not (row[s + 1] - row[0] * phi[s]).truncate(kap),
                'exact Pade module membership',
            )
    degs = [lead(row)[0] for row in basis]
    # The determinant degree is invariant under the elementary operations.
    p, q, r = basis
    determinant = (
        p[0] * (q[1] * r[2] - q[2] * r[1])
        - p[1] * (q[0] * r[2] - q[2] * r[0])
        + p[2] * (q[0] * r[1] - q[1] * r[0])
    )
    require(determinant.degree() == 2 * kap, 'unimodular determinant degree')
    require(len([c for c in determinant if c]) == 1, 'constant multiple of u^(2 kappa)')
    admissible = sum(max(0, B - deg + 1) for deg in degs)
    if h == 6:
        M = nmod_mat(2 * (kap - B - 1), ell + 1, PRIME)
        for s in range(2):
            for ii, k in enumerate(range(B + 1, kap)):
                for j in range(ell + 1):
                    if 0 <= k - j < kap:
                        M[s * (kap - B - 1) + ii, j] = phi[s][k - j]
        require(ell + 1 - M.rank() == admissible, 'dense independent rank agreement')
    return dict(
        h=h,
        a=a,
        d=d,
        ell=ell,
        prime=PRIME,
        kappa=kap,
        numerator_degree_bound=J,
        upper_G_degree=B,
        dual_rows=2 * (kap - B - 1),
        shifted_degrees=degs,
        admissible_F_dimension=admissible,
        rational_impossibility_certified=(admissible == 0),
        exact_membership_checked=True,
        unimodular_determinant_checked=True,
        reductions=reductions,
    )
