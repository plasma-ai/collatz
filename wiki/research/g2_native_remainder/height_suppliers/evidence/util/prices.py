"""Positive rational controls replay one literal rational source."""

from fractions import Fraction as Q
from .obligations import require
from .native import rational_step, MAC
from .concave import hull_budget


def verify(bits, p, d):
    r = Q(p, d)
    c = 172 - 36 * bits[0]
    R = (13 * r - c) / 128
    require(
        r > R >= 2 and r.denominator % 2 and R.denominator % 2,
        'exact mathematical obligation',
    )
    z = r
    for s in bits:
        for e in MAC[s]:
            require(
                int(z.numerator % 2 == 0) == int(e), 'exact mathematical obligation'
            )
            z = rational_step(z)
    U = [u for i, s in enumerate(bits[:-1]) for u in (7 * i + 2 + s, 7 * i + 6)]
    V = []
    z = R
    for t in range(7 * (len(bits) - 1)):
        if z.numerator % 2:
            V.append(t)
        z = rational_step(z)
    m = min(len(U), len(V))
    U, V = (U[:m], V[:m])
    h = hull_budget(U, V)
    H = max(r.numerator, r.denominator)
    k = max(range(m), key=lambda k: Q(77, 100) * U[k] - V[k])
    num = 77 * U[k] - 100 * V[k]
    critical_fail = num > 0 and 2**num > H**50
    product = r.numerator * r.denominator
    return dict(
        N=len(bits),
        p=r.numerator,
        d=r.denominator,
        R=str(R),
        real_interval=[r.numerator // r.denominator, r.numerator // r.denominator + 1],
        B=str(h['B']),
        certificate=h['certificate'],
        projective_height_bits=H.bit_length(),
        product_height_bits=product.bit_length(),
        product_half_height_pass=h['B'] <= Q(product.bit_length() - 1, 2),
        critical_slope_price_refuted=critical_fail,
        critical_witness=dict(
            k=k, U=U[k], V=V[k], lower_slope='77/100', deficit=str(Q(num, 100))
        ),
    )
