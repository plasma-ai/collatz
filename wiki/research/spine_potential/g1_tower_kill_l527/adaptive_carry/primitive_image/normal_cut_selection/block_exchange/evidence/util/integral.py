"""Exact checks for the scope of the dual norm bound and integral minima.

Exact finite coefficient lattices, image localization and primitive costs.
"""

# The retained module helper resolves after its repository-relative search path.
# ruff: noqa: E402
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
)
UTIL = (
    ROOT
    / "wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/util"
)
sys.path.insert(0, str(UTIL))
import carry_span as cs
from common import require


def extended(a, b):
    old_r, r, old_s, s, old_t, t = (a, b, 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    if old_r < 0:
        return (-old_r, -old_s, -old_t)
    return (old_r, old_s, old_t)


def saturated(u, v):
    """Z^d intersect span_Q(u,v), proved by an integral Bezout functional."""
    du = gcd(*u)
    u = tuple((x // du for x in u))
    g, lv = (0, 0)
    for x, y in zip(u, v):
        g, s, t = extended(g, x)
        lv = s * lv + t * y
    require(g == 1, "g == 1")
    v = cs.add(v, u, -lv)
    dv = gcd(*v)
    require(dv, "dv")
    v = tuple((x // dv for x in v))
    require(gcd(*v) == 1, "gcd(*v) == 1")
    minors_gcd = 0
    for i in range(len(u)):
        for j in range(i):
            minors_gcd = gcd(minors_gcd, u[i] * v[j] - u[j] * v[i])
    require(minors_gcd == 1, "minors_gcd == 1")
    return (u, v)


def minimum(T, excluded=None, odd_first=False):
    """Exact full-lattice L1 minimum, optionally excluding one coefficient line."""
    z1, z2 = ((1, 0), (0, 1))
    v1, v2 = (cs.apply(T, z1), cs.apply(T, z2))
    steps = 0
    while True:
        if cs.dot(v2, v2) < cs.dot(v1, v1):
            z1, z2, v1, v2 = (z2, z1, v2, v1)
        k = cs.combine.near(cs.dot(v1, v2), cs.dot(v1, v1))
        if not k:
            break
        z2, v2 = (cs.add(z2, z1, -k), cs.add(v2, v1, -k))
        steps += 1
    lo, hi = cs.weighted_median_interval(v1, v2)

    def candidates(k2):
        for center in {int((lo * k2).__floor__()), int((hi * k2).__floor__())}:
            for k1 in range(center - 3, center + 4):
                z = cs.add(cs.scale(z1, k1), z2, k2)
                if z == (0, 0) or (
                    excluded is not None and cs.combine.det(z, excluded) == 0
                ):
                    continue
                if odd_first and (not z[0] & 1):
                    continue
                v = cs.add(cs.scale(v1, k1), v2, k2)
                yield (cs.l1(v), z)

    best = min((row for k2 in range(-2, 3) for row in candidates(k2)))
    q1, q2, cross = (cs.dot(v1, v1), cs.dot(v2, v2), cs.dot(v1, v2))
    gram = q1 * q2 - cross * cross
    require(gram > 0, "gram > 0")
    kmax = isqrt(best[0] ** 2 * q1 // gram)
    require(kmax <= 1000, "kmax <= 1000")
    for k2 in range(-kmax, kmax + 1):
        for row in candidates(k2):
            best = min(best, row)
    require(
        best[0] == cs.l1(cs.apply(T, best[1])), "best[0] == cs.l1(cs.apply(T, best[1]))"
    )
    return (best, dict(gauss=steps, kmax=kmax))


def floorlog(x):
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return k - (x < F(2) ** k)


def lambda_case(kind, N):
    require(N % 2 == 0, "N % 2 == 0")
    actual = int(kind.removeprefix("seed")) if kind.startswith("seed") else None
    depths = (
        cs.forms.depths("tm", 2000)
        if kind == "tm"
        else [4 + i * i for i in range(1000)]
    )
    letters = cs.burst_word(300) if kind == "burst" else None
    if actual is not None:
        f = cs.orbit_coefficients(actual, N + 1)
    elif letters is not None:
        f = cs.word_coefficients(letters, N + 1)
    else:
        f = cs.coefficients(depths, N + 1)
    rows = cs.module(f, N)
    n = max((cs.degree(row) for row in rows))
    require(
        all((cs.degree(row) == n for row in rows)),
        "all((cs.degree(row) == n for row in rows))",
    )
    u, v = saturated(*(tuple((int(row[0][i]) for i in range(n + 1))) for row in rows))
    weights = [2**i * 3 ** (n - i) for i in range(n + 1)]
    T = [(weights[i] * u[i], weights[i] * v[i]) for i in range(n + 1)]
    (lambda1, z1), cert1 = minimum(T)
    (lambda2, z2), cert2 = minimum(T, z1)
    require(
        lambda1 <= lambda2 and cs.combine.det(z1, z2),
        "lambda1 <= lambda2 and cs.combine.det(z1, z2)",
    )
    E = (1 + sum((c for j, c in f.items() if j <= N - n - 1))).bit_length() - 1
    guaranteed = N + E
    prec = 5 * N + 256
    src = (
        actual
        if actual is not None
        else cs.word_source(letters, prec)
        if letters is not None
        else cs.verify_forms.original_seed(depths, prec)
    )

    def value_v2(a, b):
        value = a * src + b
        if value == 0 and actual is not None:
            return None
        require(value % (1 << prec), "value % (1 << prec)")
        return cs.forms.v2(value % (1 << prec))

    selected = []
    for z, D in ((z1, lambda1), (z2, lambda2)):
        P = cs.add(cs.scale(u, z[0]), v, z[1])
        B = [sum((P[i] * f.get(k - i, 0) for i in range(k + 1))) for k in range(n + 1)]
        for k in range(n + 1, N):
            require(
                sum((P[i] * f.get(k - i, 0) for i in range(n + 1))) == 0,
                "sum((P[i] * f.get(k - i, 0) for i in range(n + 1))) == 0",
            )
        a = cs.dot(P, weights)
        b = a + cs.dot(B, weights)
        content = gcd(a, b)
        valraw = value_v2(a, b)
        require(
            valraw is None or valraw >= guaranteed,
            "valraw is None or valraw >= guaranteed",
        )
        az, bz = (a // content, b // content)
        val = value_v2(az, bz)
        cost = F(D, content)
        odd_content = content >> cs.forms.v2(content)
        selected.append(
            dict(
                z=list(z),
                exact_value_v2=val,
                raw_v2=valraw,
                content_bits=content.bit_length(),
                odd_content_bits=odd_content.bit_length(),
                primitive_gain_floor=floorlog(F(2) ** val / cost)
                if val is not None
                else None,
                guaranteed_gain_floor=floorlog(F(2) ** guaranteed / D),
                root_sign=-((az > 0) - (az < 0)) * ((bz > 0) - (bz < 0)),
            )
        )
    image = []
    for P in (u, v):
        B = [sum((P[i] * f.get(k - i, 0) for i in range(k + 1))) for k in range(n + 1)]
        a = cs.dot(P, weights)
        image.append((a, a + cs.dot(B, weights)))
    common_two = min((cs.forms.v2(abs(x)) for pair in image for x in pair if x))
    image = [cs.scale(pair, F(1, 1 << common_two)) for pair in image]
    image = [tuple((int(x) for x in pair)) for pair in image]
    if not image[0][0] & 1:
        image.reverse()
        u, v = (v, u)
    require(image[0][0] & 1, "image[0][0] & 1")
    determinant = cs.combine.det(*image)
    intrinsic = cs.forms.v2(abs(determinant))
    modulus = 1 << intrinsic
    rho = -image[0][1] * pow(image[0][0], -1, modulus) % modulus
    require(
        all(((a * rho + b) % modulus == 0 for a, b in image)),
        "all(((a * rho + b) % modulus == 0 for a, b in image))",
    )
    E_N = (1 + sum((c for j, c in f.items() if j <= N))).bit_length() - 1
    known_precision = min(intrinsic, N + 1 + E_N - common_two)
    prefix_modulus = 1 << known_precision + common_two
    prefix_source = (
        -1
        - sum(
            (c * 2**j * pow(3**j, -1, prefix_modulus) for j, c in f.items() if j <= N)
        )
    ) % prefix_modulus
    discrepancy = (prefix_source - rho) % (1 << known_precision)
    if discrepancy:
        known_precision = cs.forms.v2(discrepancy)
    require(
        known_precision >= guaranteed - common_two,
        "known_precision >= guaranteed - common_two",
    )
    require(
        (prefix_source - rho) % (1 << known_precision) == 0,
        "(prefix_source - rho) % (1 << known_precision) == 0",
    )
    require(
        (src - rho) % (1 << known_precision) == 0,
        "(src - rho) % (1 << known_precision) == 0",
    )
    normmap = [
        (
            wi * (u[i] * image[1][1] - v[i] * image[0][1]),
            wi * (-u[i] * image[1][0] + v[i] * image[0][0]),
        )
        for i, wi in enumerate(weights)
    ]
    embed = [(aa - rho * bb, modulus * bb) for aa, bb in normmap]
    (raw1, coeff1), intrinsic_cert1 = minimum(embed, odd_first=True)
    (raw2, coeff2), intrinsic_cert2 = minimum(embed, coeff1, odd_first=True)
    independent = []
    for raw, coeff in ((raw1, coeff1), (raw2, coeff2)):
        z = (coeff[0], modulus * coeff[1] - rho * coeff[0])
        require(gcd(*z) == 1, "gcd(*z) == 1")
        s = F(cs.combine.det(z, image[1]), determinant)
        t = F(cs.combine.det(image[0], z), determinant)
        P = [(s * ui + t * vi) / (1 << common_two) for ui, vi in zip(u, v)]
        from math import lcm

        den = lcm(*(pi.denominator for pi in P))
        require(cs.forms.v2(den) <= common_two, "cs.forms.v2(den) <= common_two")
        pp = [int(pi * den) for pi in P]
        bp = [
            sum((pp[i] * f.get(k - i, 0) for i in range(k + 1))) for k in range(n + 1)
        ]
        aa = cs.dot(pp, weights)
        bb = aa + cs.dot(bp, weights)
        require(
            (aa, bb) == cs.scale(z, den) and gcd(aa, bb) == den,
            "(aa, bb) == cs.scale(z, den) and gcd(aa, bb) == den",
        )
        cost = F(raw, (1 << common_two) * abs(determinant))
        require(
            cost == F(cs.dot([abs(pi) for pi in pp], weights), den),
            "cost == F(cs.dot([abs(pi) for pi in pp], weights), den)",
        )
        actual_v = value_v2(*z)
        require(
            actual_v is None or actual_v >= known_precision,
            "actual_v is None or actual_v >= known_precision",
        )
        independent.append(
            dict(
                pair_hex=[hex(zi) for zi in z],
                lift_content_bits=den.bit_length(),
                lift_content_odd=bool(den & 1),
                exact_value_v2=actual_v,
                intrinsic_gain_floor=floorlog(F(2) ** known_precision / cost),
                actual_gain_floor=floorlog(F(2) ** actual_v / cost)
                if actual_v is not None
                else None,
                is_actual_root=actual_v is None,
                root_sign=-((z[0] > 0) - (z[0] < 0)) * ((z[1] > 0) - (z[1] < 0)),
            )
        )
    return dict(
        kind=kind,
        N=N,
        n=n,
        guaranteed=guaranteed,
        lambda1_bits=lambda1.bit_length(),
        lambda2_bits=lambda2.bit_length(),
        lambda2_gain_floor=floorlog(F(2) ** guaranteed / lambda2),
        cert1=cert1,
        cert2=cert2,
        selected=selected,
        intrinsic_precision=intrinsic,
        known_precision=known_precision,
        common_two=common_two,
        intrinsic_cert1=intrinsic_cert1,
        intrinsic_cert2=intrinsic_cert2,
        intrinsic_independent=independent,
    )


def small_checks():
    count = 0
    for T in (((1, 0), (0, 1)), ((3, -2), (1, 4)), ((1, 0), (0, 1), (2, -3), (4, 1))):
        (a, z), _ = minimum(T)
        (b, zz), _ = minimum(T, z)
        for i in range(-20, 21):
            for j in range(-20, 21):
                if (i, j) == (0, 0):
                    continue
                require(
                    cs.l1(cs.apply(T, (i, j))) >= a, "cs.l1(cs.apply(T, (i, j))) >= a"
                )
                if cs.combine.det(z, (i, j)):
                    require(
                        cs.l1(cs.apply(T, (i, j))) >= b,
                        "cs.l1(cs.apply(T, (i, j))) >= b",
                    )
                count += 1
    for H in (2, 4, 8, 16):
        Gamma, rootcost = (F(H), F(2) ** H)
        mu = F(2) ** H * (1 + F(1, H))
        gain = F(2) ** H / mu
        require(
            gain == Gamma / (1 + Gamma * rootcost / F(2) ** H),
            "gain == Gamma / (1 + Gamma * rootcost / F(2) ** H)",
        )
        require(gain < 1 < Gamma, "gain < 1 < Gamma")
    return count
