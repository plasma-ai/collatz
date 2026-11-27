"""Finite full-scale circuit certificate; author computation, not a kernel proof.

See L11126_full_scale_residual_credit/_proof.md for the strip bound.  A coordinate with
strip width sigma and m*sigma=32/3 contributes <14/39999 to quadrature
error.  The a-circle is integrated exactly first.  Evaluation uses a
Taylor logarithm, enclosed root grids, and a 1e-7 roundoff allowance.
This program certifies finite intervals only, not a cumulative H1 bound.
"""


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


from decimal import Decimal, localcontext
from fractions import Fraction
import numpy as np


def atan_bounds(inv, count):
    total = sum(
        (Fraction((-1) ** j, (2 * j + 1) * inv ** (2 * j + 1)) for j in range(count)),
        Fraction(),
    )
    following = Fraction((-1) ** count, (2 * count + 1) * inv ** (2 * count + 1))
    return (min(total, total + following), max(total, total + following))


def pi_bounds():
    a, b = atan_bounds(5, 100)
    c, d = atan_bounds(239, 30)
    return (16 * a - 4 * d, 16 * b - 4 * c)


def grid(m):
    lo, hi = pi_bounds()
    need(hi - lo < Fraction(1, 10**140), "finite evidence obligation")
    with localcontext() as ctx:
        ctx.prec = 80
        mid = (lo + hi) / 2
        pi = Decimal(mid.numerator) / Decimal(mid.denominator)
        vals = []
        for j in range(m):
            jj = j if 2 * j <= m else j - m
            x = 2 * pi * jj / m
            sq = x * x
            cterm, sterm = (Decimal(1), x)
            c, s = (cterm, sterm)
            for k in range(1, 32):
                cterm *= -sq / ((2 * k - 1) * (2 * k))
                sterm *= -sq / (2 * k * (2 * k + 1))
                c += cterm
                s += sterm
            need(abs(cterm) < Decimal("1e-50"), "finite evidence obligation")
            need(abs(sterm) < Decimal("1e-50"), "finite evidence obligation")
            vals.append(complex(float(c), float(s)))
    return np.array(vals, dtype=np.complex128)


LN2 = float(
    2
    * sum((Fraction(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(32)), Fraction())
)


def log_poly(x):
    mantissa, exponent = np.frexp(x)
    a = 2 * mantissa
    z = (a - 1) / (a + 1)
    z2 = z * z
    term = z.copy()
    result = term.copy()
    for j in range(1, 20):
        term *= z2
        result += term / (2 * j + 1)
    return (exponent - 1) * LN2 + 2 * result


def integrate_a(C, A):
    y = C.real * C.real + C.imag * C.imag
    u = A.real * A.real + A.imag * A.imag
    disc = (1 + y - u) ** 2 + 4 * u
    root = np.sqrt(disc)
    need(np.min(disc) > 0.999999999, "finite evidence obligation")
    need(np.max(disc) < 12000, "finite evidence obligation")
    need(np.max(abs(root * root - disc)) < 1e-08, "finite evidence obligation")
    value = (1 + y + u + root) / 2
    need(np.min(value) > 0.999999999, "finite evidence obligation")
    need(np.max(value) < 110, "finite evidence obligation")
    return log_poly(value)


def run():
    need(np.finfo(np.float64).eps == 2 ** (-52), "finite evidence obligation")
    need(
        sum(
            (
                Fraction(32, 3) ** k / Fraction(__import__("math").factorial(k))
                for k in range(50)
            ),
            Fraction(),
        )
        > 40000,
        "finite evidence obligation",
    )
    wg, zg, bg = (grid(256), grid(128), grid(64))
    z, b = np.meshgrid(zg, bg, indexing="ij")
    z, b = (z.reshape(-1), b.reshape(-1))
    old_total, actual_total = (0.0, 0.0)
    for w in wg:
        A = 1 - w * w
        C = A + (1 - w**4) * z + (1 - w) * b
        old_total += float(integrate_a(C, A).mean())
        actual_total += float(integrate_a(C + w * z * z * (1 - w**5), A).mean())
    old, actual = (old_total / len(wg), actual_total / len(wg))
    z, b, e = np.meshgrid(bg, bg, bg, indexing="ij")
    z, b, e = (v.reshape(-1) for v in (z, b, e))
    free_total = 0.0
    for k, w in enumerate(wg):
        A = 1 - w * w
        C = A + (1 - w**4) * z + (1 - w) * b + (1 - w**5) * e
        free_total += float(integrate_a(C, A).mean())
    free = free_total / len(wg)
    err3 = 42 / 39999 + 1e-07
    err4 = 56 / 39999 + 1e-07
    result = dict(
        source=97,
        old_cut=9,
        new_cut=14,
        old=old,
        actual=actual,
        independent=free,
        old_actual_error=err3,
        independent_error=err4,
        signed_interval=[actual - free - err3 - err4, actual - free + err3 + err4],
        full_increment_interval=[actual - old - 2 * err3, actual - old + 2 * err3],
        baseline_interval=[free - old - err3 - err4, free - old + err3 + err4],
        scope="finite author-recorded interval certificate; IEEE-754 round-to-nearest",
    )
    need(result["signed_interval"][1] < -1 / 50, "finite evidence obligation")
    need(result["full_increment_interval"][0] > 7 / 50, "finite evidence obligation")
    return result
