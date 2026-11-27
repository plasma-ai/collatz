"""Exact replay of fixed-source digit obstructions and joint-root certificates.

Only integer and rational arithmetic is used. Stored coefficients and disks
are witnesses; no solver result, floating root, or cached success is read.
Polynomial coefficients are in increasing degree throughout.
"""

import json
import math
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from .checks import need


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def bits(n):
    return tuple((n >> j) & 1 for j in range(n.bit_length()))


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j + k] += x * y
    return trim(out)


def divide(a, b):
    """Exact monic integer polynomial division, including the remainder."""
    need(bool(b) and b[-1] == 1, "monic divisor")
    r = list(a)
    q = [0] * max(0, len(a) - len(b) + 1)
    for j in range(len(q) - 1, -1, -1):
        q[j] = r[j + len(b) - 1]
        for k, c in enumerate(b):
            r[j + k] -= q[j] * c
    return trim(q), trim(r)


@lru_cache(None)
def multiplicity(p, b):
    e = 0
    while len(b) >= len(p):
        q, r = divide(b, p)
        if r:
            break
        e += 1
        b = q
    return e


def coprime_mod(a, b, prime):
    a = trim(c % prime for c in a)
    b = trim(c % prime for c in b)
    while b:
        r = list(a)
        inv = pow(b[-1], -1, prime)
        for j in range(len(a) - len(b), -1, -1):
            c = r[j + len(b) - 1] * inv % prime
            for k, v in enumerate(b):
                r[j + k] = (r[j + k] - c * v) % prime
        a, b = b, trim(r)
    return len(a) == 1


@lru_cache(None)
def core(x):
    y = x + 1
    k = (y & -y).bit_length() - 1
    n = y >> k
    b = bits(n)
    return k, n, b, multiplicity((1, 1), b)


def live_states(m, horizon):
    states = [m]
    numerator = denominator = 1
    for _ in range(horizon):
        x = states[-1]
        numerator *= 3 if x & 1 else 1
        denominator *= 2
        if numerator < denominator:
            break
        states.append(step(x))
    return states


def product_at_most_one(exponents):
    """Certify sum exponent*log(base)<=0 by clearing denominators."""
    common = math.lcm(*(v.denominator for v in exponents.values()))
    left = right = 1
    for base, exponent in exponents.items():
        need(base > 0, "positive logarithm base")
        power = int(exponent * common)
        if power > 0:
            left *= base**power
        elif power < 0:
            right *= base ** (-power)
    return left <= right


def zadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def zmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def norm_upper(z):
    denominator = 10**8
    square = (z[0] ** 2 + z[1] ** 2) * denominator**2
    n = math.isqrt(square.numerator // square.denominator)
    if n * n < square:
        n += 1
    return Q(n, denominator)


def taylor(p, z):
    out = []
    for k in range(len(p)):
        value = (Q(0), Q(0))
        for j in range(len(p) - 1, k - 1, -1):
            value = zadd(zmul(value, z), (Q(p[j] * math.comb(j, k)), Q(0)))
        out.append(value)
    return out


def root_disk(p, witness):
    z = tuple(Q(v) for v in witness["center"])
    r, rho = Q(witness["radius"]), Q(witness["rho"])
    terms = taylor(p, z)
    upper = lambda v: abs(v[0]) + abs(v[1])
    tail = upper(terms[0]) + sum(upper(v) * r**j for j, v in enumerate(terms[2:], 2))
    linear = max(abs(terms[1][0]), abs(terms[1][1])) * r
    need(0 < r and linear > tail, "strict rational Taylor root disk")
    need(norm_upper(z) + r <= rho < 1, "root disk lies inside unit circle")


@lru_cache(None)
def joint_weight(rho, radius):
    """One fixed dyadic weight per polynomial enclosure and outer radius."""
    if rho >= radius:
        return Q(0)
    power = (radius / rho) ** 1024
    numerator = 0
    while Q(2) ** (numerator + 1) <= power:
        numerator += 1
    return Q(numerator, 1024)


def check_certificate(row, bank):
    m, horizon, stride = row["source"], row["horizon"], row["stride"]
    need(
        m > 0 and horizon > 0 and stride == 4,
        "fixed ordinary source and four-step blocks",
    )
    xs = live_states(m, horizon)
    need(len(xs) - 1 == row["live_edges"], "actual live horizon, without a reset")
    denominator = row["denominator"]
    need(denominator > 0, "positive coefficient denominator")
    a, b = (Q(v, denominator) for v in row["a_b"])
    gp, gm = (Q(v, denominator) for v in row["gammas"])
    bound, radius = Q(row["M"]), Q(row["radius"])
    need(0 < radius < 1, "one fixed Jensen radius")
    need(all(0 <= v <= bound for v in (a, b, gp, gm)), "common coefficient cap")
    features = []
    seen = set()
    for item in row["features"]:
        index = item["factor"]
        need(index not in seen and 0 <= index < len(bank), "distinct bank feature")
        seen.add(index)
        data = bank[index]
        p, kind, scale = tuple(data["polynomial"]), data["kind"], data["scale"]
        c = Q(item["numerator"], denominator)
        need(c != 0 and c <= bound, "nonzero coefficient and positive cap")
        weight = Q(0)
        if kind == "root":
            if "root" in data:
                weight = joint_weight(Q(data["root"]["rho"]), radius)
            if weight == 0:
                kind = "positive"
        if c < 0:
            if kind == "root":
                need(weight == Q(item["weight"]), "same root weight at every horizon")
                rho = Q(data["root"]["rho"])
                need(
                    0 < weight and rho < radius,
                    "negative root remains inside fixed radius",
                )
                need(
                    Q(2) ** weight.numerator <= (radius / rho) ** weight.denominator,
                    "exact rational joint Jensen weight",
                )
                need(-c <= bound * weight, "joint negative coefficient cap")
            elif kind == "plus":
                need(-c <= gp, "positive-evaluation price cap")
            elif kind == "minus":
                need(-c <= gm, "removed-zero derivative price cap")
            else:
                need(False, "no unpaid negative feature")
        features.append((p, kind, scale, c, weight))

    values = []
    for x in xs:
        k, n, poly, e = core(x)
        counts = [multiplicity(p, poly) for p, _, _, _, _ in features]
        plus = math.prod(
            scale**count
            for (_, kind, scale, _, _), count in zip(features, counts)
            if kind == "plus"
        )
        minus = math.prod(
            scale**count
            for (_, kind, scale, _, _), count in zip(features, counts)
            if kind == "minus"
        )
        derivative = sum(
            poly[j] * math.comb(j, e) * (-1) ** (j - e) for j in range(e, len(poly))
        )
        need(plus <= n.bit_count() <= len(poly), "integer positive-evaluation budget")
        need(
            derivative != 0 and abs(derivative) % minus == 0,
            "nonzero removed derivative and divisibility",
        )
        need(abs(derivative) <= len(poly) ** (e + 1), "derivative logarithmic budget")
        charge = sum(
            (w * count for (_, _, _, _, w), count in zip(features, counts)), Q(0)
        )
        need(
            Q(2) ** charge.numerator * (1 - radius) ** charge.denominator <= 1,
            "finite joint Jensen budget",
        )
        values.append(
            [
                Q(count, e + 1 if kind == "minus" else 1)
                for (_, kind, _, _, _), count in zip(features, counts)
            ]
        )

    for u in range(0, len(xs) - stride, stride):
        v = u + stride
        k, n, _, _ = core(xs[u])
        nk, nn, _, _ = core(xs[v])
        exponents = {}

        def add(base, value):
            exponents[base] = exponents.get(base, Q(0)) + value

        add(2, -stride + b * (nk - k))
        add(3, Q(sum(x & 1 for x in xs[u:v])))
        add(nn, a)
        add(n, -a)
        for (_, _, scale, c, _), before, after in zip(features, values[u], values[v]):
            add(scale, c * (after - before))
        add(u + 1, 1 - gp - gm)
        add(v + 1, -(1 - gp - gm))
        need(
            product_at_most_one(exponents),
            ("exact ordered block inequality", m, horizon, u),
        )


def carry_polynomial(y, shifted):
    binary = bits(y)
    carry = 0
    out = []
    for j in range(len(binary) + 2):
        first = binary[j] if j < len(binary) else 0
        second = (
            (binary[j - 1] if 0 <= j - 1 < len(binary) else 0)
            if shifted
            else int(j == 0)
        )
        carry = (first + second + carry) // 2
        out.append(carry)
    need(carry == 0, "retained carry terminal")
    return tuple(out)


def combination(*terms):
    out = [0] * max(len(p) for _, p in terms)
    for c, p in terms:
        for j, v in enumerate(p):
            out[j] += c * v
    return trim(out)


def identities_and_obstructions():
    states = set()
    for m, horizon in (
        (27, 65),
        (31, 65),
        (63728127, 400),
        (2**22 - 1, 22),
        (2**55 - 1, 55),
    ):
        x = m
        for _ in range(horizon + 1):
            states.add(x)
            x = step(x)
    for x in sorted(states):
        y = x + 1
        dy, c, e = bits(y), carry_polynomial(y, True), carry_polynomial(y, False)
        triple = combination((1, dy), (1, (0,) + dy), (-2, c), (1, (0,) + c))
        successor = combination((1, dy), (1, (1,)), (-2, e), (1, (0,) + e))
        need(triple == bits(3 * y), "full multiplication carry polynomial")
        need(successor == bits(y + 1), "full addition carry polynomial")
        need(
            (0,) + bits(step(x) + 1) == (triple if x & 1 else successor),
            "full actual shifted branch polynomial, including terminals",
        )

    xs = live_states(27, 55)
    runs = lambda y: Counter(len(r) for r in bin(y)[2:].split("0") if r)
    need(xs[11:16] == [91, 137, 206, 103, 155], "same-source histogram witness")
    need(
        core(91)[0] == core(155)[0] == 2 and runs(92) == runs(156),
        "histogram and trailing valuation cancel",
    )
    need(
        Q(27, 16) ** 2 > Q(4, 3) ** 3,
        "histogram obstruction through slope three halves",
    )

    weights = {
        u: 1
        for u in (6, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 22, 23, 24, 25, 29, 32, 35)
    }
    weights.update({44: 4, 48: 9})
    numerator = denominator = (1,)
    delta_k = odd = total = 0
    clock = Q(1)
    for u, w in weights.items():
        k, _, before, _ = core(xs[u])
        nk, _, after, _ = core(xs[u + 1])
        for _ in range(w):
            numerator = multiply(numerator, after)
            denominator = multiply(denominator, before)
        delta_k += w * (nk - k)
        odd += w * (xs[u] & 1)
        total += w
        clock *= Q(u + 2, u + 1) ** w
    need(
        numerator == multiply(denominator, (1, 1, 1, 1)),
        "exact weighted polynomial cancellation",
    )
    need((delta_k, odd, total) == (0, 22, 31), "weighted integer orbit statistics")
    need(Q(3**22, 2**31) ** 2 > clock**3, "pointwise factor-class obstruction")
    minus = [5]
    for _ in range(36):
        x = minus[-1]
        minus.append((3 * x - 1) // 2 if x & 1 else x // 2)
    need(
        minus[24] == minus[36] == 5 and sum(x & 1 for x in minus[24:36]) == 8,
        "actual minus-control closed segment of three four-step blocks",
    )
    need(9**4 * 25 > 8**4 * 37, "minus-control obstruction to four-step blocks")
    need(5 > 4, "five-map positive fair-reference drift")
    print(
        f"Digit identities on {len(states)} states; both source-27 obstructions replayed."
    )


def run():
    identities_and_obstructions()
    path = (
        Path(__file__).resolve().parents[1] / "assets" / "joint_root_certificates.json"
    )
    data = json.loads(path.read_text())
    bank, rows = data["polynomials"], data["certificates"]
    polys = [tuple(item["polynomial"]) for item in bank]
    need(len(polys) == len(set(polys)), "unique polynomial bank")
    primes = (65521, 65519, 65497)
    need(
        all(all(p % d for d in range(2, math.isqrt(p) + 1)) for p in primes),
        "prime moduli for exact coprimality certificates",
    )
    for j, (p, item) in enumerate(zip(polys, bank)):
        need(
            len(p) > 1 and p[0] == p[-1] == 1 and all(type(v) is int for v in p),
            "nonconstant monic integer polynomial with constant one",
        )
        for q in polys[:j]:
            need(
                any(coprime_mod(p, q, prime) for prime in primes),
                "pairwise coprime polynomial bank",
            )
        kind, scale = item["kind"], item["scale"]
        need(kind in ("root", "plus", "minus", "positive"), "declared feature class")
        if kind == "plus":
            need(scale == abs(sum(p)) > 1, "positive-evaluation feature scale")
        elif kind == "minus":
            need(
                scale == abs(sum(c * (-1) ** j for j, c in enumerate(p))) > 1,
                "nonzero negative-evaluation feature scale",
            )
        else:
            need(scale == 2, "root or nonnegative feature scale")
        if "root" in item:
            root_disk(p, item["root"])

    basic = [
        (27, 22),
        (27, 55),
        (27, 58),
        (31, 22),
        (31, 55),
        (63728127, 55),
        (63728127, 100),
        (63728127, 200),
        (63728127, 375),
    ]
    scouts = [
        27,
        31,
        47,
        71,
        91,
        103,
        155,
        63728127,
        95592191,
        143388287,
        215082431,
        322623647,
        483935471,
        725903207,
        1088854811,
        1224961663,
        1837442495,
        2756163743,
        4134245615,
        6201368423,
        9302052635,
        10464809215,
        15697213823,
        16762600895,
        24192687259,
        27216773167,
    ]
    expected = {
        (m, h, radius) for m, h in basic for radius in ("9/10", "19/20", "49/50")
    }
    expected.update((m, 120, "9/10") for m in scouts)
    expected.update(
        (
            (2**22 - 1, 21, "9/10"),
            (2**55 - 1, 54, "9/10"),
            (1008932249296231, 160, "9/10"),
        )
    )
    actual = [(r["source"], r["horizon"], r["radius"]) for r in rows]
    need(
        len(actual) == len(set(actual)) and set(actual) == expected,
        "exact certificate coverage",
    )
    for row in rows:
        check_certificate(row, bank)
    print(f"Exact joint-root certificates: {len(rows)}; polynomial bank: {len(bank)}.")
