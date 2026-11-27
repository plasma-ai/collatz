"""Check the paid evaluation-kernel factor and the actual prefix map."""

from checks import require
import json
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_poly
from source import check, conv, kernel, orbit_source


def norm(poly, D):
    return sum((abs(int(a)) * 2**i * 3 ** (D - i) for i, a in enumerate(poly)))


def mapped(A, B, o, e, d, Fpre):
    k = o + d
    return (B * Fpre + 2**e * fmpz_poly([0] * k + [1]) * A, B)


def run():
    D, L, o, e, d = (8, 14, 2, 1, 5)
    phi = orbit_source(31, 100)[d:]
    f = orbit_source(27, 100)
    Fpre = fmpz_poly([0, 0, 1])
    factor = fmpz_poly([-2, 3])
    rows, _ = kernel(phi, D, L)
    full, _ = kernel(f, D + o + d, L + o + d)
    check(
        len(rows) == 4 and len(full) == 11, 'forward image is not the full carry kernel'
    )
    k = o + d
    n = D + k
    prefix_norm = norm(Fpre, k)
    forward = max(3**k + prefix_norm, 2 ** (e + k))
    reverse = max(F(1, 2 ** (e + k)), F(1, 3**k) + F(prefix_norm, 3**k * 2 ** (e + k)))
    for Bco in rows:
        B = fmpz_poly(Bco)
        A = fmpz_poly(conv(Bco, phi, D + 1))
        AA, BB = (factor * A, factor * B)
        q, r = divmod(AA, factor)
        check(not r and q == A, 'integral A division')
        q, r = divmod(BB, factor)
        check(not r and q == B, 'integral B division')
        small = norm(A, D) + norm(B, D)
        large = norm(AA, D + 1) + norm(BB, D + 1)
        check(
            large <= 12 * small and 12 * small <= (D + 1) * large,
            'both exact factor norm inequalities',
        )
        C, Q = mapped(A, B, o, e, d, Fpre)
        C1, Q1 = mapped(AA, BB, o, e, d, Fpre)
        check(
            C1 == factor * C and Q1 == factor * Q,
            'prefix map commutes with actual common factor',
        )
        paid = norm(C, n) + norm(Q, n)
        check(
            paid <= forward * small and small <= reverse * paid,
            'both charged prefix norm bounds',
        )
    return dict(
        source_rank=len(rows),
        full_carry_rank=len(full),
        prefix_o=o,
        prefix_e=e,
        tail_d=d,
        source_D_L=[D, L],
        carry_n_N=[n, L + k],
        prefix_coefficient_norm=prefix_norm,
        forward_norm_bound=forward,
        inverse_on_image_norm_bound=str(reverse),
        common_factor=[-2, 3],
    )
