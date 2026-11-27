"""Exact auxiliary repair tests; guards remain active under Python -O."""

from math import gcd, isqrt
from flint import fmpz_mat
from .exact import Module, source, hnf_rows, apply, split, ev, v2


def index(sub, sup):
    if not sup:
        if not not sub:
            raise ArithmeticError('Exact obligation failed: not sub')
        return 1
    A, B = (fmpz_mat(sub), fmpz_mat(sup))
    a, b = (int((A * A.transpose()).det()), int((B * B.transpose()).det()))
    z = a // b
    if not (a == z * b and isqrt(z) ** 2 == z):
        raise ArithmeticError(
            'Exact obligation failed: a == z * b and isqrt(z) ** 2 == z'
        )
    return isqrt(z)


def block(label, x, p, k, caps, n0, n1):
    c = source(x, n1 + 2, p)
    C = (p - 2) * x + 1
    mod = Module('F', c, p, k, caps, C)
    low = Module('F', c, p, k, [b - 1 for b in caps], C)
    K0, Ks = (mod.kernel_at(n0), low.kernel_at(n0))
    K1 = mod.kernel_at(n1)
    B0 = split(mod, K0)[0] if K0 else []
    B1 = split(mod, K1)[0] if K1 else []
    R0 = hnf_rows(apply(mod.rows(n0, n1), K0))
    Rs = hnf_rows(apply(low.rows(n0, n1), Ks))
    g0 = gcd(*[ev(J, C) for J in B0]) if B0 else 0
    g1 = gcd(*[ev(J, C) for J in B1]) if B1 else 0
    r, s, q = (len(R0), len(Rs), n1 - n0)
    if not len(B0) - len(B1) == r - s:
        raise ArithmeticError('Exact obligation failed: len(B0) - len(B1) == r - s')
    res = dict(
        label=label,
        x=x,
        p=p,
        k=k,
        caps=caps,
        block=[n0, n1],
        incoming_head=c[:n0],
        resets=[(i, c[i]) for i in range(n0, n1) if c[i]],
        residual_ranks=[r, s],
        image_ranks=[len(B0), len(B1)],
        W=[v2(g0), v2(g1)],
        odd_value=[abs(g) >> v2(g) if g else 0 for g in [g0, g1]],
    )
    if r == s:
        iR = index(Rs, R0)
        iB = index(B1, B0)
        if not iB == 2**r * iR:
            raise ArithmeticError('Exact obligation failed: iB == 2 ** r * iR')
        if not all((not any(row[: q - r]) for row in R0)):
            raise ArithmeticError(
                'Exact obligation failed: all((not any(row[:q - r]) for row in R0))'
            )
        res.update(
            cap_ratio=[v2(iR), iR >> v2(iR)],
            image_index=[v2(iB), iB >> v2(iB)],
            excess=v2(iR) - (v2(g1) - v2(g0)) if g0 and g1 else None,
        )
    return res
