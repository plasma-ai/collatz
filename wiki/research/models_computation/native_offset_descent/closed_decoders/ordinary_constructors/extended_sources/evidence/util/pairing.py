"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F

from .checks import require
from .core import affine, at, co, iv, prods


def run():
    A = (1, 2)
    B = (1, 2, 3)
    P = A * 7 + B
    Q = A * 8 + B
    R = P * 3 + Q
    V = P * 2 + Q
    fP = affine(P)
    fR = affine(R)
    fV = affine(V)
    a, alpha = fR
    b, beta = fV
    c0 = fP[1] / (1 - fP[0])
    cr = alpha / (1 - a)
    cv = beta / (1 - b)
    delta = cr - cv

    require(
        0 < a < 1 < b and a * a * b < 1 and (cr > c0),
        '0 < a < 1 < b and a * a * b < 1 and (cr > c0)',
    )
    require(at(iv(fV), cr) > c0, 'at(iv(fV), cr) > c0')
    for w in (P, Q, R, V):
        f = affine(w)
        bd = (F(32, 3) * f[0], (32 * f[1] - 4) / 3)
        require(bd in prods(w, (F(1), F(0))), 'bd in prods(w, (F(1), F(0)))')
        require(
            all(
                (
                    bd[0] >= t[0] and at(bd, c0) >= at(t, c0)
                    for t in prods(w, (F(1), F(0)))
                )
            ),
            'all((bd[0] >= t[0] and at(bd, c0) >= at(t, c0) for t in prods(w, (F(1), F(0)))))',
        )
    nR, ER = (len(R), sum(R))
    NR = int(alpha * 2**ER)
    mod = 2 ** (ER + 1)
    res = (2**ER - NR) * pow(3**nR, -1, mod) % mod
    L = next((res + k * mod for k in range(3) if (res + k * mod) % 3 == 2))
    require(L > 0, 'L > 0')
    require(
        L == 5480438818006206029326126183088123
        and 3 * mod == 15576890575604482885591488987660288,
        'stated native floor and modulus',
    )
    for ell in range(1, 9):
        aa = a**ell
        p = 3 ** (nR * ell)
        q = 2 ** (ER * ell)
        K = p + q
        lam = (aa * b + 1) / (b * (aa + 1))
        rho = aa * b * lam
        H = (lam, (1 - lam) * cv)
        NV = int(beta * 2**84)
        require(
            H == (F(3**53 * p + 2**84 * q, 3**53 * K), -F(NV * q, 3**53 * K)),
            'explicit coefficient formula including translation sign',
        )
        W = R * ell
        require(W[-len(V) :] == V, 'W[-len(V):] == V')
        Z = W[: -len(V)]
        S = W + V + Z
        bell = cv + b * (1 - aa * aa) * delta / (1 - b * aa * aa)
        if ell == 1:
            require(bell < 530, 'uniform all-ell height threshold')
        require(
            (len(S), sum(S)) == (2 * ell * nR, 2 * ell * ER),
            '(len(S), sum(S)) == (2 * ell * nR, 2 * ell * ER)',
        )
        require(
            co(H, affine(V)) == co(affine(V), H), 'co(H, affine(V)) == co(affine(V), H)'
        )
        require(
            co(H, affine(S)) == co(affine(W * 2), H),
            'co(H, affine(S)) == co(affine(W * 2), H)',
        )
        require(0 < rho < 1 and 1 / b < lam < 1, '0 < rho < 1 and 1 / b < lam < 1')
        require(
            L > bell and at(H, cr) > at(iv(fV), cr) > c0,
            'L > bell and at(H, cr) > at(iv(fV), cr) > c0',
        )
        require(
            all((3 ** len(V) * K % x.denominator == 0 for x in H)),
            'all((3 ** len(V) * K % x.denominator == 0 for x in H))',
        )
        hbd = (F(32, 3) * lam, (32 * H[1] - 4) / 3)
        zbd = (F(32, 3) * rho, (32 * (1 - rho) * bell - 4) / 3)
        for t in prods(S, H) + prods(V, co(iv(fV), H)):
            require(
                any((bd[0] >= t[0] and at(bd, L) >= at(t, L) for bd in (hbd, zbd))),
                'any((bd[0] >= t[0] and at(bd, L) >= at(t, L) for bd in (hbd, zbd)))',
            )
