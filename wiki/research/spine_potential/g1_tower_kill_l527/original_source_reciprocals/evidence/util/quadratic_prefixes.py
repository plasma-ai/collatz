"""Positive quadratic prefix forms with complete source, content and pole costs.

All optimizations here use the displayed finite fixture and modulus lists.
The global all-integer-parameter optimizer is in quadratic_optimum.py.
"""

from fractions import Fraction as F
from math import gcd, isqrt, log2
from .checking import require
from .fixtures import base_fixtures, build, lower_fixtures
from .lower_moments import add, evaluate, mul, primitive, vq
from .prefix_costs import full_lift, logq, scaled


def expand_form(u, v, A, B, C):
    return add(
        add(scaled(mul(u, u), A), scaled(mul(u, v), 2 * B)), scaled(mul(v, v), C)
    )


def inverse_form(u, v, g):
    b, a = u
    d, c = v
    z, y, x = g
    delta = a * d - b * c
    Z = [
        2 * (d * d * x - c * d * y + c * c * z),
        -2 * b * d * x + (a * d + b * c) * y - 2 * a * c * z,
        2 * (b * b * x - a * b * y + a * a * z),
    ]
    q = gcd(*Z)
    A, B, C = [w // q for w in Z]
    require(A > 0 and C > 0 and (A * C > B * B), "inverse form positive definite")
    require(2 * delta * delta % q == 0, "inverse form conductor integer")
    T = 2 * delta * delta // q
    raw = expand_form(u, v, A, B, C)
    require(raw == scaled(g, T), "exact inverse change of basis")
    recovered, content = primitive(raw)
    require(recovered == g and content == T, "conductor equals full content")
    D = A * C - B * B
    disc = 4 * x * z - y * y
    require(T * T * disc == 4 * delta * delta * D, "full discriminant identity")
    require(
        2 * delta * gcd(delta, D) % T == 0,
        "joint determinant and form determinant divisor",
    )
    return dict(
        A=A,
        B=B,
        C=C,
        form_determinant=D,
        delta=delta,
        q=q,
        content=T,
        discriminant=disc,
        form_gap_ratio=str(F(D, A * C)),
    )


def source_normal_form(m, exponent):
    z = 2**exponent
    h = (z + m * m - 1) // (m * m)
    deficit = m * m * h - z
    q = deficit // m + 1
    c = m * q - deficit
    require(
        0 <= deficit < m * m and 1 <= q <= m and (1 <= c <= m),
        "near-monomial bounded correction",
    )
    require(4 * h > m * m and 4 * h * c > q * q, "near-monomial strict positivity")
    raw = [c, -q, h]
    require(evaluate(raw, m) == z, "near-monomial exact source power")
    g, t = primitive(raw)
    require(t & t - 1 == 0, "near-monomial full content is binary")
    require(
        sum((abs(x) for x in raw)) <= F(z, m * m) + 2 * m + 1,
        "near-monomial explicit height bound",
    )
    return g


def exponent_three(n):
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def d_two_optimum(f, L):
    forms = [primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])]
    u, v = forms[-2:]
    b, a = u
    d, c = v
    q = 3**L
    root, mod = (0, 1)
    for _ in range(L):
        root = next(
            (
                root + j * mod
                for j in range(3)
                if ((root + j * mod) ** 2 + 2) % (3 * mod) == 0
            )
        )
        mod *= 3
    roots = {root % q, -root % q}
    centers = [-F(c + d, a + b)]
    if a != b:
        centers.append(-F(c - d, a - b))

    def height(B):
        raw = expand_form(u, v, B * B + 2, B, 1)
        return sum((abs(x) for x in raw))

    winners = []
    for rr in roots:
        residue = (rr - d * pow(b, -1, q)) % q if q > 1 else 0
        lo = ((min(centers) - residue) / q).__floor__() - 2
        hi = ((max(centers) - residue) / q).__ceil__() + 2
        while lo < hi:
            mid = (lo + hi) // 2
            if height(residue + q * mid) <= height(residue + q * (mid + 1)):
                hi = mid
            else:
                lo = mid + 1
        B = residue + q * lo
        require(
            height(B) <= height(B - q) and height(B) <= height(B + q),
            "D2 congruence class exact convex minimum",
        )
        winners.append((height(B), abs(B), B))
    B = min(winners)[2]
    raw = expand_form(u, v, B * B + 2, B, 1)
    g, T = primitive(raw)
    require(T % q == 0 and B * B + 2 - B * B == 2, "D2 content and fixed determinant")
    require(
        vq(evaluate(g, f["M"])) == 2 * f["N"][-2] + int(B % 2 == 0) - vq(T),
        "D2 exact original-source precision ceiling",
    )
    return (
        g,
        dict(
            requested_ternary_exponent=L,
            selected_B=B,
            raw_height=min(winners)[0],
            original_content=T,
            root_modulus=q,
        ),
    )


def modular_roots(value, prime, exponent):
    roots, mod = ({0}, 1)
    for _ in range(exponent):
        roots = {
            x + j * mod
            for x in roots
            for j in range(prime)
            if ((x + j * mod) ** 2 - value) % (prime * mod) == 0
        }
        mod *= prime
        require(bool(roots), "split norm modular roots exist")
    return (sorted(roots), mod)


def d23_branches(f, L, r):
    forms = [primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])]
    u, v = forms[-2:]
    b, a = u
    d, c = v
    N, Nt = f["N"][-2:]
    K = Nt - N
    n = int(evaluate(u, f["M"])) // 2**N
    m = int(evaluate(v, f["M"])) // 2**Nt
    roots2, q2 = modular_roots(-23, 2, r)
    roots3, q3 = modular_roots(-23, 3, L)
    centers = [-F(c + d, a + b)]
    if a != b:
        centers.append(-F(c - d, a - b))
    modulus = q2 * q3

    def height(B):
        return sum((abs(x) for x in expand_form(u, v, B * B + 23, B, 1)))

    rows = []
    for root2 in roots2:
        res2 = (root2 - 2**K * m * pow(n, -1, q2)) % q2 if q2 > 1 else 0
        for root3 in roots3:
            res3 = (root3 - d * pow(b, -1, q3)) % q3 if q3 > 1 else 0
            residue = (
                res2 + q2 * ((res3 - res2) * pow(q2, -1, q3) % q3) if q3 > 1 else res2
            )
            lo = ((min(centers) - residue) / modulus).__floor__() - 2
            hi = ((max(centers) - residue) / modulus).__ceil__() + 2
            while lo < hi:
                mid = (lo + hi) // 2
                if height(residue + modulus * mid) <= height(
                    residue + modulus * (mid + 1)
                ):
                    hi = mid
                else:
                    lo = mid + 1
            B = residue + modulus * lo
            require(
                height(B) <= height(B - modulus) and height(B) <= height(B + modulus),
                "D23 exact convex minimum on each CRT branch",
            )
            require(
                ((B * n + 2**K * m) ** 2 + 23 * n * n) % q2 == 0,
                "D23 original-source root congruence",
            )
            require(
                ((B * b + d) ** 2 + 23 * b * b) % q3 == 0,
                "D23 ternary content root congruence",
            )
            raw = expand_form(u, v, B * B + 23, B, 1)
            g, T = primitive(raw)
            require(T % q3 == 0, "D23 full content includes requested ternary factor")
            result = test_one(f, "D23_joint_congruence", g)
            require(
                result["form_determinant"] == 23,
                "D23 primitive inverse form determinant",
            )
            require(
                result["source_valuation"] >= 2 * N + r - vq(T),
                "D23 primitive source precision after full content",
            )
            if r > 0:
                require(
                    vq(T) == 0,
                    "D23 binary source class has no binary coefficient content",
                )
            result.update(
                requested_ternary_exponent=L,
                requested_binary_exponent=r,
                root2=root2,
                root3=root3,
                selected_B=B,
                raw_height=height(B),
                original_content=T,
                root_modulus=modulus,
                high_source=result["source_valuation"] >= Nt,
            )
            rows.append(result)
    winner = min(rows, key=lambda x: (x["raw_height"], abs(x["selected_B"])))
    for row in rows:
        row["raw_norm_winner"] = row is winner
    return rows


def test_one(f, name, g):
    g, t0 = primitive(g)
    m = f["M"]
    require(
        len(g) == 3 and g[2] > 0 and (4 * g[2] * g[0] > g[1] ** 2),
        "primitive source numerator strictly positive",
    )
    forms = [primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])]
    u, v = forms[-2:]
    result = inverse_form(u, v, g)
    value = evaluate(g, m)
    nu = vq(value)
    N = f["N"][-2]
    require(vq(result["delta"]) == N, "original earlier clock in determinant")
    if nu < N:
        require(vq(result["q"]) == 1 + nu, "low precision exact inverse gcd")
        require(
            vq(result["content"]) == 2 * N - nu, "low precision exact content charge"
        )
    A, B, C = (result[k] for k in ("A", "B", "C"))
    ns = int(evaluate(u, m)) // 2**N
    nt = int(evaluate(v, m)) // 2 ** f["N"][-1]
    K = f["N"][-1] - N
    local = A * ns * ns + 2 ** (K + 1) * B * ns * nt + 2 ** (2 * K) * C * nt * nt
    require(
        2 ** (2 * N) * local == result["content"] * value,
        "original-source congruence identity",
    )
    cp, cc, image, kappa = full_lift(f, g)
    height = sum((abs(x) for x in g))
    result.update(
        name=f["name"],
        candidate=name,
        source=m,
        N=f["N"],
        primitive=g,
        source_value=str(value),
        source_valuation=nu,
        source_gain=(nu - log2(height)) / 2,
        height=height,
        form_weight_bits=max((abs(x).bit_length() for x in (A, B, C))),
        conductor_v2=vq(result["content"]),
        conductor_bits=result["content"].bit_length(),
        C_min=cp,
        C_min_v2=vq(cp),
        C_min_bits=cp.bit_length(),
        residues=cc,
        residue_bits=max((abs(c).bit_length() for c in cc)),
        image=str(image),
        image_log2=logq(image),
        image_v2=vq(image),
        kappa=str(kappa),
    )
    return result


def direct_content_tests(fixtures):
    count = 0
    for f in fixtures:
        forms = [
            primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])
        ]
        u, v = forms[-2:]
        delta = u[1] * v[0] - v[1] * u[0]
        for A in range(1, 9):
            for C in range(1, 9):
                cap = isqrt(A * C - 1)
                for B in range(-cap, cap + 1):
                    if gcd(A, B, C) != 1:
                        continue
                    g, T = primitive(expand_form(u, v, A, B, C))
                    D = A * C - B * B
                    require(
                        2 * delta * delta % T == 0, "direct conductor square divisor"
                    )
                    require(2 * delta * D % T == 0, "direct form-determinant divisor")
                    require(
                        T * T * (4 * g[0] * g[2] - g[1] * g[1])
                        == 4 * delta * delta * D,
                        "direct discriminant identity",
                    )
                    count += 1
    return count


def run():
    base = base_fixtures()
    positive = lower_fixtures(base)
    rows = []
    for f in positive:
        forms = [
            primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])
        ]
        unweighted = add(mul(forms[-2], forms[-2]), mul(forms[-1], forms[-1]))
        rows.append(test_one(f, "unweighted_adjacent", unweighted))
        rows.append(test_one(f, "low_precision_control", [1, 1, 1]))
        exponent = 4 * f["M"].bit_length() + 2
        rows.append(
            test_one(
                f, "source_power_near_monomial", source_normal_form(f["M"], exponent)
            )
        )
        forms = [
            primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])
        ]
        limit = min(exponent_three(forms[-2][1]), exponent_three(forms[-1][1]))
        for L in sorted({0, limit // 2, limit}):
            g, extra = d_two_optimum(f, L)
            result = test_one(f, "D2_ternary_congruence", g)
            require(
                result["form_determinant"] == 2,
                "D2 inverse form preserves primitive determinant",
            )
            result.update(extra)
            rows.append(result)
    weighted = [
        45193410238024521020132847810830717,
        10705721639913184069793557423783220938761838,
        634010994234017863597362534089458318020264504006117,
    ]
    rows.append(test_one(base[2], "weighted_core_comparator", weighted))
    for f in base[4:]:
        rows.append(test_one(f, "signed_or_quinary_algebra_control", [1, 1, 1]))
    d23 = []
    for f in (base[0], base[2]):
        forms = [
            primitive([b, f["multiplier"] ** s])[0] for b, s in zip(f["B"], f["S"])
        ]
        limit = min(exponent_three(forms[-2][1]), exponent_three(forms[-1][1]))
        K = f["N"][-1] - f["N"][-2]
        for L in sorted({0, limit // 2, limit}):
            for r in (0, K + 1, 2 * K + 2):
                d23.extend(d23_branches(f, L, r))
    long_gap = build("long_gap", (6, 7, 40), ("E", "E"))
    x = 2**6 * long_gap["M"] - 1
    word = "O" * 6 + "E" + "O" * 7 + "E" + "O" * 40
    for letter in word:
        require(
            (x % 2 == 1) == (letter == "O"),
            "long-gap complete 55-letter ordinary replay",
        )
        x = (3 * x + 1) // 2 if letter == "O" else x // 2
    require(x + 1 == 3**40 * long_gap["banks"][-1], "long-gap final odd run endpoint")
    forms = [
        primitive([b, long_gap["multiplier"] ** s])[0]
        for b, s in zip(long_gap["B"], long_gap["S"])
    ]
    limit = min(exponent_three(forms[-2][1]), exponent_three(forms[-1][1]))
    for L in (0, limit):
        g, extra = d_two_optimum(long_gap, L)
        result = test_one(long_gap, "D2_long_gap", g)
        result.update(
            extra, high_source=result["source_valuation"] >= long_gap["N"][-1]
        )
        require(not result["high_source"], "D2 long-gap high-source branch excluded")
        rows.append(result)
        for r in (0, long_gap["N"][-1] - long_gap["N"][-2] + 1):
            branch_rows = d23_branches(long_gap, L, r)
            if r > 0:
                require(
                    all((x["high_source"] for x in branch_rows)),
                    "D23 long-gap source repair actually reaches branch",
                )
            d23.extend(branch_rows)
    require(
        F(9 * (8 * base[3]["M"] - 1 - 7), 4096) == 0,
        "actual source-seven old guard remains zero",
    )
    require(
        8 * -1 == 9 * -1 + 1 and 32 == 25 + 7,
        "signed and quinary full reset identities",
    )
    count = direct_content_tests(positive + base[4:])
    long_data = {key: long_gap[key] for key in ("M", "N", "S", "B", "banks")}
    return dict(
        full_lifts=rows,
        d23_full_lifts=d23,
        direct_content_cases=count,
        long_gap_fixture=long_data,
    )
