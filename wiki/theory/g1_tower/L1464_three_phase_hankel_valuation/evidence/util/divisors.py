"""Exact sparse-operator identities, specialization dividends, and sign bounds."""

from fractions import Fraction as F
from flint import fmpq, fmpq_poly, fmpz
from .checks import ck
from .pencil import coefficients, phi


def order(p):
    if not p:
        return 10**9
    return next(i for i in range(p.degree() + 1) if p[i])


def shift(p, r):
    if r >= 0:
        return p.left_shift(r)
    ck(all(p[i] == 0 for i in range(-r)))
    return p.right_shift(-r)


def apply_F(vals, j, k):
    # First multiply the three sparse commuting shift factors.
    result = {0: fmpq_poly(1)}
    for degree, coefficient in (
        (1, fmpq_poly([2]).left_shift(k)),
        (3, fmpq_poly([8]).left_shift(3 * k + 1)),
        (3, fmpq_poly([8]).left_shift(3 * k + 2)),
    ):
        out = dict(result)
        for r, c in result.items():
            out[r + degree] = out.get(r + degree, fmpq_poly(0)) - coefficient * c
        result = out
    return sum(c * vals[j - r] for r, c in result.items())


def operator_checks():
    for d in (1, 2, 3):
        C = 3 * d * (d + 1) // 2
        for X in (0, 3, -7):
            for eta in (1, -1):
                vals = {0: fmpq_poly([X - eta]).left_shift(C)}
                for j in range(1, 71):
                    vals[j] = shift(vals[j - 1], d + (j + 2) // 3) - fmpq_poly(
                        [eta * 2**j]
                    ).left_shift(C)
                for j in range(0, -71, -1):
                    vals[j - 1] = shift(
                        vals[j] + fmpq_poly([eta * fmpq(2) ** j]).left_shift(C),
                        -(d + (j + 2) // 3),
                    )
                prev = vals
                for l in range(1, 6):
                    cur = {
                        j: apply_F(prev, j, l - 1)
                        for j in range(min(prev) + 7, max(prev) + 1)
                    }
                    # F_-1 has q-orders down to -4. Multiply by q^4
                    # before comparing the exact recursion.
                    for j in range(max(min(cur), min(prev) + 10), max(cur) + 1):
                        rhs = (
                            shift(prev[j - 3], 4)
                            - 2 * shift(prev[j - 4], 3)
                            - 8 * shift(prev[j - 6], 2)
                            - 8 * shift(prev[j - 6], 3)
                            + 16 * shift(prev[j - 7], 1)
                            + 16 * shift(prev[j - 7], 2)
                            + 64 * shift(prev[j - 9], 1)
                            - 128 * prev[j - 10]
                        )
                        # q^(j+3d) can have negative exponent, so clear
                        # it on the appropriate side of this identity.
                        power = j + 3 * d
                        if power >= 0:
                            ck(shift(cur[j], 4) == shift(rhs, power))
                        else:
                            ck(shift(cur[j], 4 - power) == rhs)
                        ck(order(cur[j]) >= l * j - 5 * l * l + (3 * d + 1) * l)
                    prev = cur


def cyclo_exponent(n, m):
    return sum(max(0, n - 3 * m * (k + (k + 1) // 2)) for k in range(1, n + 1))


def q_bound(n, d=1):
    C = 3 * d * (d + 1) // 2
    ls = [min(i // 7, n // 10) for i in range(n)]
    return max(0, sum(l * (n - 1) - 5 * l * l + (3 * d + 1) * l - C for l in ls))


def content_checks():
    rows = []
    for n, eq, em in (
        (7, 19, {1: 5}),
        (14, 132, {1: 22, 2: 3}),
        (21, 417, {1: 49, 2: 12, 3: 4}),
    ):
        ck(q_bound(n) <= eq)
        for m in range(1, n + 1):
            ck(cyclo_exponent(n, m) <= em.get(m, 0))
        cc, den, content = coefficients(n)
        E = sum(phi(2 * i) for i in range(n))
        scalar = 2**E * 3 ** (n * (n - 1))
        ck(scalar % den == 0)
        Cn = content * (scalar // den)
        odd = Cn
        while odd % 2 == 0:
            odd //= 2
        generic = 3**eq * 5 ** em.get(2, 0) * 19 ** em.get(3, 0)
        ck(odd % generic == 0)
        guaranteed = (
            3 ** q_bound(n) * 5 ** cyclo_exponent(n, 2) * 19 ** cyclo_exponent(n, 3)
        )
        ck(odd % guaranteed == 0)
        surplus = odd // generic
        rows.append(
            dict(
                n=n,
                q_bound=q_bound(n),
                generic_q_order=eq,
                arithmetic_surplus_factors=[
                    (int(p), int(k)) for p, k in fmpz(surplus).factor()
                ],
            )
        )
    return rows


def estimate_checks():
    ck(3**12 > 2**19)
    # Machin's identity with one alternating lower bound for atan(1/5)
    # and atan(1/239)<1/239 proves pi^2>49/5.
    pi_lower = 16 * (F(1, 5) - F(1, 3 * 5**3)) - F(4, 239)
    ck(pi_lower * pi_lower > F(49, 5))
    C_upper = F(1, 486) + F(5001, 1600) * F(5, 49 * 81)
    ck(C_upper < F(3, 500))
    eta_upper = F(247, 882) - (F(2, 9) - F(23, 600) - F(3, 500)) * F(19, 12)
    ck(eta_upper == -F(8531, 5292000))
    # Uniform negative leading estimate for all shifts s/n>=-1/4.
    u = F(6, 7)
    f = lambda u: (
        -F(133, 7200) * u**3
        - F(13, 720) * u**2
        + u / 14
        - F(2, 147)
        - F(7, 216)
        + F(19, 2000)
    )
    df = lambda u: -F(133, 2400) * u * u - F(13, 360) * u + F(1, 14)
    curvature = F(133, 1600) + F(13, 360)
    upper = f(u) + df(u) ** 2 / (2 * curvature)
    ck(upper == -F(845401, 4543182000))
    ck(df(F(10, 7)) == -F(47, 504))
    return dict(eta_upper=str(eta_upper), shift_uniform_upper=str(upper))
