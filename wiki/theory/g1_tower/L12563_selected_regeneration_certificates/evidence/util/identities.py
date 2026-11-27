"""Exact full-head and translated three-block identity tests."""

from flint import fmpz_poly
from . import arithmetic as ar


def order(p):
    return next((i for i, x in enumerate(p) if x), None)


def construct(c, cuts, translated=False):
    a, b, d = cuts
    Hhead = fmpz_poly(c[:a]) if translated else fmpz_poly([])
    U = fmpz_poly([0] * a + [c[a]]) if translated else fmpz_poly(c[: a + 1])
    V = fmpz_poly([0] * (a + 1) + c[a + 1 : b + 1])
    W = fmpz_poly([0] * (b + 1) + c[b + 1 : d + 1])
    B = [U * U * (U + V), -U * (3 * U + 2 * V), 2 * U - W]
    S = U + V + W
    ar.need(
        B[0] + B[1] * S + B[2] * S * S == -W * (V + W) * (V + W),
        'B[0] + B[1] * S + B[2] * S * S == -W * (V + W) * (V + W)',
    )
    if translated:
        B = [B[0] - Hhead * B[1] + Hhead * Hhead * B[2], B[1] - 2 * Hhead * B[2], B[2]]
        S = Hhead + S
        ar.need(
            B[0] + B[1] * S + B[2] * S * S == -W * (V + W) * (V + W),
            'B[0] + B[1] * S + B[2] * S * S == -W * (V + W) * (V + W)',
        )
    H = B[0].gcd(B[1]).gcd(B[2])
    A = []
    for P in B:
        quotient, remainder = divmod(P, H)
        ar.need(remainder.is_zero(), 'remainder.is_zero()')
        A.append(quotient)
    ar.need(
        not A[0].gcd(A[1]).gcd(A[2]).degree(), 'not A[0].gcd(A[1]).gcd(A[2]).degree()'
    )
    sign = 1 if ar.value(H) > 0 else -1
    ar.need(ar.value(H) != 0, 'ar.value(H) != 0')
    A = [sign * P for P in A]
    F = fmpz_poly(c)
    residual = A[0] + A[1] * F + A[2] * F * F
    contact = order(residual)
    ar.need(
        contact is not None and contact < len(c),
        'contact is not None and contact < len(c)',
    )
    m0 = max(A[0].degree() + 1, A[1].degree() + 2, A[2].degree() + 2, 2)
    guard = ar.value(W) < 2 * ar.value(U)
    return (
        A,
        dict(
            cuts=list(cuts),
            common_factor=[int(x) for x in H],
            translated=translated,
            head_degree=Hhead.degree(),
            contact=contact,
            min_order=m0,
            max_order=contact - m0 + 2,
            sign_guard=guard,
            ratio_W_U=str(ar.value(W) / ar.value(U)),
        ),
    )
