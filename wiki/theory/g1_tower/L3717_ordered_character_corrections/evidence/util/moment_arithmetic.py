"""Complete moments and exact outward rational logarithm bounds."""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb, exp, isqrt
import polynomials as ex
from polynomials import require


def log_bounds(x, terms=36):
    x = Q(x)
    if x <= 0:
        raise ValueError("log argument")
    scale = 0
    while x >= 2:
        x /= 2
        scale += 1
    while x < 1:
        x *= 2
        scale -= 1

    def unit(y):
        z = (y - 1) / (y + 1)
        partial = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)))
        tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
        return (partial, partial + tail)

    lo, hi = unit(x)
    two_lo, two_hi = unit(Q(2))
    if scale >= 0:
        lo, hi = (lo + scale * two_lo, hi + scale * two_hi)
    else:
        lo, hi = (lo + scale * two_hi, hi + scale * two_lo)
    precision = 10**22
    return (
        Q((lo * precision).__floor__(), precision),
        Q((hi * precision).__ceil__(), precision),
    )


def sqrt_bounds(x, digits=24):
    x = Q(x)
    scale = 10**digits
    k = isqrt(x.numerator * scale * scale // x.denominator)
    lo, hi = (Q(k, scale), Q(k + 1, scale))
    require(lo * lo <= x < hi * hi, "lo * lo <= x < hi * hi")
    return (lo, hi)


def gauss2(moment):
    one, e, m2, m3 = map(Q, moment)
    require(one == 1, "one == 1")
    variance = m2 - e * e
    if variance == 0:
        return {
            "energy_upper": str(e),
            "mass_upper": str(log_bounds(e)[1]),
            "constant": True,
        }
    A = (m3 - e * m2) / variance
    B = (e * m3 - m2 * m2) / variance
    require(B > 0, "B > 0")
    disc = A * A - 4 * B
    dlo, dhi = sqrt_bounds(disc)
    lm_lo, lm_hi = ((A - dhi) / 2, (A - dlo) / 2)
    lp_lo, lp_hi = ((A + dlo) / 2, (A + dhi) / 2)
    require(
        0 < lm_lo <= lm_hi < e < lp_lo <= lp_hi,
        "0 < lm_lo <= lm_hi < e < lp_lo <= lp_hi",
    )
    wp_lo, wp_hi = ((e - lm_hi) / dhi, (e - lm_lo) / dlo)
    require(0 <= wp_lo <= wp_hi <= 1, "0 <= wp_lo <= wp_hi <= 1")
    upper = log_bounds(lm_hi)[1] + wp_hi * log_bounds(lp_hi / lm_lo)[1]
    lower = log_bounds(lm_lo)[0] + wp_lo * log_bounds(lp_lo / lm_hi)[0]
    den = 10**6
    candidate = max(1, int(exp(float(upper)) * den) + 1)
    while log_bounds(Q(candidate, den))[0] < upper:
        candidate += 1
    energy = Q(candidate, den)
    return {
        "A": str(A),
        "B": str(B),
        "mass_upper": str(upper),
        "mass_lower_for_gauss_value": str(lower),
        "energy_upper": str(energy),
        "energy_upper_decimal": float(energy),
        "nodes_decimal": [float((lm_lo + lm_hi) / 2), float((lp_lo + lp_hi) / 2)],
        "large_weight_decimal": float((wp_lo + wp_hi) / 2),
        "gauss_log_decimal": float(upper),
        "jensen_energy": float(e),
    }


def full_moments(q, B, order=3):
    identity = {(0, Q(1)): 1}
    powers = [identity]
    for j in range(1, order + 1):
        powers.append(ex.mul(powers[-1], B))
    qpower = identity
    moments, sizes = ([1], [])
    for k in range(1, order + 1):
        qpower = ex.mul(qpower, q)
        value = 0
        maximum = 0
        for j in range(k + 1):
            full = ex.mul(qpower, powers[j])
            value += comb(k, j) * ex.norm(full)
            maximum = max(maximum, len(full))
        moments.append(value)
        sizes.append(maximum)
    g = ex.mul(q, B)
    require(
        moments[1] == ex.norm(q) + ex.norm(g), "moments[1] == ex.norm(q) + ex.norm(g)"
    )
    return (moments, sizes)


def zero_time_weight(pair):
    out = defaultdict(int)
    for f in pair:
        rows = defaultdict(list)
        for (t, r), coefficient in f.items():
            rows[t].append((r, coefficient))
        for row in rows.values():
            for r, a in row:
                for v, b in row:
                    out[r / v] += a * b
    return {r: c for r, c in out.items() if c}
