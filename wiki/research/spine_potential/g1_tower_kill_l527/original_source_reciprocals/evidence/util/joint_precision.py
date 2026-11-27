"""Exact positive weights with both coefficient content and source precision."""

from fractions import Fraction as F
from math import gcd, log2
from .checking import require
from .fixtures import base_fixtures
from .lower_moments import add, evaluate, primitive, vq
from .prefix_costs import full_lift, logq, power, vp as val
from .positive_weight_cone import minimum


def content_local(u, v, A, B, e, p):
    """Predicted p-order of full content, including a common weight factor."""
    w = gcd(A, B)
    A, B = (A // w, B // w)
    b, a = u
    d, c = v
    h = val(a * d - b * c, p)
    base = val(w, p)
    if h == 0 or A % p == 0 or B % p == 0:
        return base
    if a % p:
        require(c % p != 0, "shared leading coordinate is a unit")
        top = A * a**e + B * c**e
    else:
        require(b % p != 0 and d % p != 0, "shared constant coordinate is a unit")
        top = A * b**e + B * d**e
    return base + min(val(top, p), h + val(e, p))


def exact_content_tests():
    checked = 0
    pairs = [
        ([1, 1], [1, 3]),
        ([1, 3], [4, 3]),
        ([2, 3], [1, 9]),
        ([1, 9], [28, 27]),
        ([3, 2], [7, 4]),
        ([0, 1], [1, 1]),
    ]
    for u, v in pairs:
        for e in (1, 2, 3, 4, 6, 8, 9, 10):
            pu, pv = (power(u, e), power(v, e))
            for A in range(1, 9):
                for B in range(1, 9):
                    raw = add([A * z for z in pu], [B * z for z in pv])
                    _, t = primitive(raw)
                    for p in (2, 3, 5, 7, 11):
                        require(
                            val(t, p) == content_local(u, v, A, B, e, p),
                            "exact prime-by-prime content",
                        )
                        checked += 1
    return checked


def crt(x, q, y, two):
    return (x + q * ((y - x) * pow(q, -1, two) % two)) % (q * two) if two > 1 else x % q


def one(f, L, r, e=2, construction="cone"):
    i = len(f["N"]) - 2
    forms = [primitive([b, 3**s])[0] for b, s in zip(f["B"], f["S"])]
    u, v = forms[i : i + 2]
    N, K = (f["N"][i], f["K"][i])
    n = int(evaluate(u, f["M"])) // 2**N
    m = int(evaluate(v, f["M"])) // 2 ** (N + K)
    require(
        n > 0 and m > 0 and (n % 2 == m % 2 == 1),
        "same positive odd original source values",
    )
    q, two = (3**L, 2**r)
    x = -pow(v[0], e, q) * pow(pow(u[0], e, q), -1, q) % q if q > 1 else 0
    y = (
        -pow(2, e * K, two) * pow(m, e, two) * pow(pow(n, e, two), -1, two) % two
        if two > 1
        else 0
    )
    Q, z = (q * two, crt(x, q, y, two))
    hu, hv = (sum(u) ** e, sum(v) ** e)
    h = gcd(n, m)
    up, vp = ((n // h) ** e, 2 ** (e * K) * (m // h) ** e)
    require(gcd(up, vp) == 1 and gcd(up, Q) == 1, "positive coin coefficients coprime")
    require(
        (up * z + vp) % Q == 0, "joint content-source class equals positive coin class"
    )
    if construction == "cone":
        A, B, height = minimum(Q, z, hu, hv)
    else:
        require(Q > up * vp, "unit-multiplier construction above explicit threshold")
        B = Q * pow(vp, -1, up) % up if up > 1 else 0
        B = B or up
        A = (Q - vp * B) // up
        require(
            A >= 1 and B >= 1 and (up * A + vp * B == Q),
            "explicit positive unit coin solution",
        )
        height = A * hu + B * hv
    require(
        (A - x * B) % q == 0 and (A - y * B) % two == 0,
        "both original congruences retained",
    )
    ell = (up * A + vp * B) // Q
    require(
        ell >= 1 and up * A + vp * B == Q * ell, "strictly positive coin multiplier"
    )
    raw = add([A * z for z in power(u, e)], [B * z for z in power(v, e)])
    g, t = primitive(raw)
    value = int(evaluate(g, f["M"]))
    nu = vq(value)
    require(
        t % q == 0 and sum(raw) == height and (value > 0),
        "full polynomial content, norm and nonroot",
    )
    require(
        vq(evaluate(raw, f["M"])) >= e * N + r, "requested original source precision"
    )
    require(
        evaluate(raw, f["M"]) == 2 ** (e * N) * h**e * Q * ell,
        "positive coin source identity",
    )
    for p in (2, 3, 5, 7, 11):
        require(
            val(t, p) == content_local(u, v, A, B, e, p), "selected exact local content"
        )
    ratio_guaranteed = F(2 ** (e * N) * Q, height)
    ratio_actual = F(2**nu, sum(g))
    xi = F(int(evaluate(u, f["M"])), sum(u))
    require(
        ratio_guaranteed <= ratio_actual, "guaranteed gain below full primitive gain"
    )
    require(ratio_guaranteed <= (xi / h) ** e, "positive coin precision ceiling")
    require(ratio_actual <= xi**e, "positive power pair source envelope")
    if ell == 1 and h == 1:
        require(t // 2 ** vq(t) == q, "unit coin exact odd content")
        require(ratio_guaranteed == ratio_actual, "unit coin primitive gain is exact")
    if construction == "unit_coin":
        require(
            F(height, Q) - F(hu, up) == F(B, Q) * (hv - F(hu * vp, up)),
            "exact unit coin saturation error",
        )
    cp, c, image, kappa = full_lift(f, g)
    row = dict(
        fixture=f["name"],
        source=str(f["M"]),
        pair=i,
        degree=e,
        L=L,
        r=r,
        construction=construction,
        weights=[str(A), str(B)],
        modulus=str(Q),
        residue=str(z),
        coin_multiplier=str(ell),
        bank_gcd=str(h),
        raw_height=str(height),
        content=str(t),
        primitive=[str(a) for a in g],
        norm=str(sum(g)),
        source_value=str(value),
        source_valuation=nu,
        high_source=nu >= f["N"][-1],
        source_envelope=str(xi),
        guaranteed_ratio=str(ratio_guaranteed),
        actual_ratio=str(ratio_actual),
        guaranteed_gain=(e * N + log2(Q) - log2(height)) / e,
        actual_gain=(nu - log2(sum(g))) / e,
        saturation_ceiling=log2(xi.numerator) - log2(xi.denominator) - log2(h),
        full_multiplier=str(cp),
        multiplier_v2=vq(cp),
        residues=[str(z) for z in c],
        residue_bits=max((abs(z).bit_length() for z in c)),
        reciprocal_image=str(image),
        reciprocal_log2=logq(image),
        kappa=str(kappa),
    )
    return row


def run():
    content_cases = exact_content_tests()
    signed_quinary_cases = 0
    rows = []
    base = base_fixtures()
    for f in (base[0], base[2], base[3]):
        forms = [primitive([b, 3**s])[0] for b, s in zip(f["B"], f["S"])]
        u, v = forms[-2:]
        limit = min(val(u[1], 3), val(v[1], 3))
        K = f["K"][-1]
        for L in sorted({0, limit // 2, limit}):
            for r in sorted({0, 2 * K, 2 * K + 8}):
                rows.append(one(f, L, r))
        N = f["N"][-2]
        n = int(evaluate(u, f["M"])) // 2**N
        m = int(evaluate(v, f["M"])) // 2 ** f["N"][-1]
        h = gcd(n, m)
        threshold = ((n // h) ** 2 * 2 ** (2 * K) * (m // h) ** 2).bit_length()
        for r in (threshold, threshold + 16):
            rows.append(one(f, limit, r, construction="unit_coin"))
    for f in base[4:]:
        forms = [
            primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])
        ]
        u, v = forms[-2:]
        for A, B in ((1, 1), (2, 3), (9, 1)):
            _, t = primitive(
                add([A * z for z in power(u, 2)], [B * z for z in power(v, 2)])
            )
            for p in (2, 3, 5):
                require(
                    val(t, p) == content_local(u, v, A, B, 2, p),
                    "signed and quinary local algebra control",
                )
                signed_quinary_cases += 1
    return dict(
        content_cases=content_cases,
        signed_quinary_cases=signed_quinary_cases,
        rows=rows,
    )
