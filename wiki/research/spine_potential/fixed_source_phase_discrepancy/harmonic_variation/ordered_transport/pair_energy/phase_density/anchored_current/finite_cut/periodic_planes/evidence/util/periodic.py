"""Exact finite tests for the two-place and determinant repairs.

Synthetic tapes test identities and
inequality feasibility, never an ordinary divergent Collatz source.
"""

import json
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, gcd, isqrt, log2
from pathlib import Path

from .checks import require

HERE = Path(__file__).resolve().parents[1]
N = 1400
TAIL = (
    sum((F(2**r, 3 ** (7 * r // 10)) for r in range(10)), F(0))
    / 3
    / (1 - F(1024, 2187))
)


def mechanical(kind, n):
    def fl(j):
        if kind == "r2":
            return isqrt(j * j // 2)
        if kind == "r3half":
            return isqrt(3 * j * j) // 2
        return isqrt(3 * j * j) - j

    return [fl(j + 2) - fl(j + 1) for j in range(n)]


def prefix(e, always_three=False):
    out = [(0, 1, 0, F(0), F(1))]
    o, P, C = 0, 1, 0
    for j, bit in enumerate(e):
        if bit or always_three:
            o += 1
            P *= 3
            C = 3 * C + bit * 2**j
        out.append((o, P, C, F(C, P), F(P, 2 ** (j + 1))))
    return out


def candidates(e, cmax=159, minimum=F(3, 2), always_three=False):
    ps = prefix(e, always_three)
    out = []
    for c in range(3, min(cmax, len(e) // 2) + 1):
        for u in range(c + 1):
            L = u + c
            while L < len(e) and e[L] == e[L - c]:
                L += 1
            if F(L - u, c) < minimum or L >= len(e) - 50:
                continue
            a, _, Cu, _, _ = ps[u]
            ab, Pab, Cuv, _, _ = ps[u + c]
            b = ab - a
            if 3**b <= 2**c:
                continue
            Cv = (Cuv - 3**b * Cu) // 2**u
            require(Cuv == 3**b * Cu + 2**u * Cv, "exact obligation 61")
            d = 3**a * (3**b - 2**c)
            X3 = -Cu * (3**b - 2**c) - 2**u * Cv
            x = (Pab, 3**a * 2**c, X3)
            rp = F(X3, d)
            require(
                F(Cu, 3**a) * d + X3 == -(2**u) * Cv,
                "finite-center rationalization exact debit",
            )
            oL, PL, CL, sL, lamL = ps[L]
            residue = -CL * pow(PL, -1, 2**L) % 2**L
            require((residue * d - X3) % 2**L == 0, "exact obligation 68")
            sapp = ps[u][3] + F(Cv, 3**b) / ps[u][4] / (1 - F(2**c, 3**b))
            require(sapp == -rp and sapp >= sL, "exact obligation 70")
            out.append(dict(u=u, c=c, L=L, a=a, b=b, brep=oL - a - b, d=d, x=x, rp=rp))
    return out, ps


def det(rows):
    x, y, z = rows
    return (
        x[0] * (y[1] * z[2] - y[2] * z[1])
        - x[1] * (y[0] * z[2] - y[2] * z[0])
        + x[2] * (y[0] * z[1] - y[1] * z[0])
    )


def independent(x, y):
    return any(x[i] * y[j] != x[j] * y[i] for i in range(3) for j in range(i))


def triple_test(rows, slo, shi):
    K = min(rows[i]["c"] + rows[j]["L"] for i in range(3) for j in range(3) if i != j)
    J = min(
        rows[i]["a"] + rows[i]["b"] + rows[j]["a"]
        for i in range(3)
        for j in range(3)
        if i != j
    )
    D = 2**K * 3**J
    dt = det([r["x"] for r in rows])
    require(dt % D == 0, "exact obligation 91")
    errors = [
        max(abs(slo * r["d"] + r["x"][2]), abs(shi * r["d"] + r["x"][2])) for r in rows
    ]
    bound = sum(
        (
            rows[i]["x"][0] * rows[j]["x"][1] * errors[k]
            for i, j, k in permutations(range(3))
        ),
        F(0),
    )
    require(abs(dt) <= bound, "exact obligation 94")
    certified = bound < D
    if certified:
        require(dt == 0, "exact obligation 97")
    return dict(
        K=K,
        J=J,
        zero=(dt == 0),
        certified=certified,
        log2_bound_over_D=(log2(bound.numerator) - log2(bound.denominator) - log2(D))
        if bound
        else -999,
        profile=[(r["u"], r["c"], r["L"]) for r in rows],
    )


def run_mechanical(kind):
    e = mechanical(kind, N)
    rows, ps = candidates(e)
    slo = ps[-1][3]
    shi = slo + TAIL / ps[-1][4]
    powers = []
    for r in rows:
        L, d = r["L"], r["d"]
        sL, lamL = ps[L][3:]
        re = (shi - sL) * lamL
        ra = (-r["rp"] - sL) * lamL
        err = max(abs(slo + r["rp"]), abs(shi + r["rp"]))
        require(err <= (re + ra) / lamL, "exact obligation 115")
        product = d * err / F(2**L)
        upper = (re + ra) / 3 ** r["brep"]
        require(product < upper, "exact obligation 118")
        H = max(map(abs, r["x"]))
        powers.append((log2(product.numerator) - log2(product.denominator)) / log2(H))
    # Deduplicate proportional integer triples, then order by height.
    unique = {}
    for r in rows:
        g = gcd(gcd(r["x"][0], r["x"][1]), abs(r["x"][2]))
        primitive = tuple(t // g for t in r["x"])
        unique.setdefault(primitive, r)
    seq = sorted(unique.values(), key=lambda r: (max(map(abs, r["x"])), r["c"], r["u"]))
    triples = [
        triple_test(seq[j : j + 3], slo, shi)
        for j in range(len(seq) - 2)
        if independent(seq[j]["x"], seq[j + 1]["x"])
        and independent(seq[j + 1]["x"], seq[j + 2]["x"])
    ]
    certified = [t for t in triples if t["certified"]]
    breaks = [t for t in triples if not t["zero"]]
    # Repair the arbitrary height-order choice: test EVERY triple, grouping
    # certified planes by their primitive rational normal. Sharing two
    # independent points would force the planes to be identical.
    planes = {}
    all_triples = 0
    all_certified = 0
    for indices in combinations(range(len(seq)), 3):
        sample = [seq[i] for i in indices]
        if not independent(sample[0]["x"], sample[1]["x"]):
            continue
        all_triples += 1
        tr = triple_test(sample, slo, shi)
        if not tr["certified"]:
            continue
        all_certified += 1
        x, y = sample[0]["x"], sample[1]["x"]
        normal = (
            x[1] * y[2] - x[2] * y[1],
            x[2] * y[0] - x[0] * y[2],
            x[0] * y[1] - x[1] * y[0],
        )
        g = gcd(gcd(abs(normal[0]), abs(normal[1])), abs(normal[2]))
        sign = 1 if next(z for z in normal if z) > 0 else -1
        key = tuple(sign * z // g for z in normal)
        planes.setdefault(key, set()).update(indices)
    plane_summary = sorted(
        [
            dict(
                points=len(ids),
                min_c=min(seq[i]["c"] for i in ids),
                max_c=max(seq[i]["c"] for i in ids),
            )
            for ids in planes.values()
        ],
        key=lambda q: (-q["points"], q["max_c"]),
    )
    # The candidate global R <= 3 bound is false; audit its particular N=1400 cut separately.
    longps = prefix(mechanical(kind, 1800))
    r1400lo = (longps[-1][3] - longps[1400][3]) * longps[1400][4]
    r1400hi = r1400lo + TAIL * longps[1400][4] / longps[-1][4]
    require(r1400hi < 3, "exact obligation 160")
    bad = next(j for j in range(100) if (slo - ps[j][3]) * ps[j][4] > 3)
    return dict(
        cases=len(rows),
        product_logH_range=[min(powers), max(powers)],
        candidate_global_bound_counterexample=dict(
            n=bad, lower=float((slo - ps[bad][3]) * ps[bad][4])
        ),
        cut_1400_tail_enclosure=[float(r1400lo), float(r1400hi)],
        distinct_points=len(seq),
        triples=len(triples),
        certified_zero=len(certified),
        nonzero=len(breaks),
        certified_examples=certified[:3],
        nonzero_examples=breaks[:3],
        all_triples=all_triples,
        all_certified=all_certified,
        certified_planes=plane_summary,
    )


def actual_tape(m, n, p=3, inj=1):
    e = []
    for _ in range(n):
        b = m % 2
        e.append(b)
        m = (p * m + inj) // 2 if b else m // 2
    return e


def actual_checks():
    result = []
    for m in [27, 31]:
        e = actual_tape(m, 500)
        ps = prefix(e)
        for h in [22, 55, 100, 200, 400]:
            o, P, C, s, lam = ps[h]
            require((m * P + C) % 2**h == 0, "exact obligation 186")
            if P > 2**h:
                d = P - 2**h
                rp = -F(C, d)
                require((m * d + C) % 2**h == 0 and rp < 0, "exact obligation 190")
            result.append(dict(m=m, H=h, odd=o, expanding=P > 2**h))
        # All-prefix determinant exact local law, retaining the real source.
        for h in range(1, 398):
            xs = [(ps[t][1], 2**t, -ps[t][2]) for t in [h, h + 1, h + 2]]
            require(
                det(xs) == 2 * ps[h][1] * 2 ** (2 * h) * (e[h] - e[h + 1]),
                "exact obligation 195",
            )
    for h in [22, 55, 100, 200]:
        m = 2**h - 1
        require(actual_tape(m, h) == [1] * h, "exact obligation 198")
        require((3**h - 2**h) * (m + 1) % 2**h == 0, "exact obligation 199")
    m = 2**55 - 1
    ps = prefix(actual_tape(m, 61))
    theta = m + ps[-1][3]
    require(
        theta - 2**55 == F(29 * 2**55, 3**57),
        "moving all-odd formal center is not the actual future center",
    )
    cycle = actual_tape(-5, 120)
    require(cycle == [1, 1, 0] * 40, "exact obligation 201")
    _, P, C, _, _ = prefix(cycle[:3])[-1]
    require(-F(C, P - 8) == -5, "exact obligation 203")
    return result


def fair_counts():
    alpha = log2(2) / log2(3)
    entropy = -alpha * log2(alpha) - (1 - alpha) * log2(1 - alpha)
    rho = 2 ** (entropy - 1)
    counts = [1]
    rows = []
    for n in range(1, 401):
        nxt = [0] * (n + 1)
        for k, v in enumerate(counts):
            if 3**k > 2**n:
                nxt[k] += v
            if 3 ** (k + 1) > 2**n:
                nxt[k + 1] += v
        counts = nxt
        if n in [22, 55, 100, 200, 400]:
            k = next(k for k in range(n + 1) if 3**k > 2**n)
            B = sum(counts)
            require(
                n * B >= comb(n, k), "exact obligation 224"
            )  # cyclic-minimum lower bound
            require(
                B <= sum(comb(n, j) for j in range(k, n + 1)), "exact obligation 225"
            )
            rows.append(dict(n=n, survival_count=B, log2_count_over_n=log2(B) / n))
    return dict(alpha=alpha, entropy=entropy, rho=rho, rows=rows)


def mahler_check():
    # G(x)=ceil(3x/2) has affine branch coefficient 3/2 at EVERY step.
    # Its parity is the additive digit, not the multiplicative exponent.
    x = 1
    vals = []
    e = []
    for n in range(600):
        vals.append(x)
        e.append(x % 2)
        x = (3 * x + (x % 2)) // 2
    require(vals[:6] == [1, 2, 3, 5, 8, 12], "exact obligation 240")
    # Substituting those digits into a Collatz multiplier fails at x=2.
    require(3 != 2 // 2, "exact obligation 242")
    rs, ps = candidates(e, cmax=159, minimum=F(11, 10), always_three=True)
    slo = ps[-1][3]
    shi = slo + 1 / ps[-1][4]
    prod_exponents = []
    for r in rs:
        require((r["d"] - r["x"][2]) % 2 ** r["L"] == 0, "exact obligation 248")
        require(-1 <= r["rp"] <= 0, "exact obligation 249")
        err = max(abs(slo + r["rp"]), abs(shi + r["rp"]))
        product = err * r["d"] / 2 ** r["L"]
        require(product <= 2 / F(3 ** r["brep"]), "exact obligation 252")
        H = max(map(abs, r["x"]))
        prod_exponents.append(
            (log2(product.numerator) - log2(product.denominator)) / log2(H)
        )
    return dict(
        values=vals[:12],
        first_transport_failure=dict(n=1, x=2, G=3, shortcut=1),
        correctly_transported_prefixes=len(rs),
        product_logH_range=[min(prod_exponents), max(prod_exponents)]
        if prod_exponents
        else [],
        center_interval=[float(1 + slo), float(1 + shi)],
    )


def high_drift_test():
    rs, ps = candidates(mechanical("r3half", 1400), minimum=F(11, 10))
    slo = ps[-1][3]
    shi = slo + TAIL / ps[-1][4]
    outside = []
    for r in rs:
        err = max(abs(slo + r["rp"]), abs(shi + r["rp"]))
        product = err * r["d"] / 2 ** r["L"]
        H = max(map(abs, r["x"]))
        # A nonnegative raw exponent means that the elementary divisor/size
        # bound does not win even before its fixed source constant is paid.
        if r["d"] >= 2 ** r["L"] and product < 1:
            outside.append(
                dict(
                    u=r["u"],
                    c=r["c"],
                    L=r["L"],
                    brep=r["brep"],
                    raw_Liouville_log2_gap=log2(r["d"]) - r["L"],
                    product_logH=(log2(product.numerator) - log2(product.denominator))
                    / log2(H),
                )
            )
    require(outside, "exact obligation 276")
    return dict(
        slope="sqrt(3)/2",
        cases=len(rs),
        beyond_elementary_price=len(outside),
        examples=outside[:6],
    )


def tail_gap_test():
    # e = product_j (1^(6*4^j) 0^(2*4^j)). Every complete block gains
    # at least length/8 in log2(lambda), and the within-block minimum of
    # log2(lambda)-n/8 is at an endpoint. Yet the tail at the start of
    # each zero run is exponentially large in the repeating period c.
    require(3**6 > 2**9, "uniform positive drift for tail-gap construction")
    rows = []
    u = a = 0
    for j in range(6):
        q = 4**j
        c = 5 * q
        b = 5 * q
        L = u + 6 * q
        brep = q
        require(15 * u < 8 * c, "bounded preperiod/period ratio")
        require(7 * brep >= a + b, "positive share of repeated odd steps")
        # Future sum begins after 2q zeros. Every infinite binary tape
        # with infinitely many ones has real carry sum >= 1 whenever finite.
        lower = F(2 ** (2 * q), 3**brep)
        require(lower > 1, "tail/payment ratio grows, so no subspace saving follows")
        rows.append(
            dict(
                j=j,
                u=u,
                c=c,
                L=L,
                brep=brep,
                log2_tail_payment_lower=log2(lower.numerator) - log2(lower.denominator),
            )
        )
        u += 8 * q
        a += 6 * q
    # A backward predecessor need not be a coefficient survivor.
    require(actual_tape(54, 1) == [0], "even backward predecessor dips immediately")
    require(54 // 2 == 27, "same ordinary target is reached")
    return rows


def native_checks():
    families = [("110", "101"), ("1101110", "1110110"), ("11110111000", "11110110100")]
    switch = mechanical("r2", 1000)
    result = []
    for w0, w1 in families:
        ell = len(w0)
        p = sum(map(int, w0))
        P = 3**p
        Q = 2**ell
        C0 = prefix(list(map(int, w0)))[-1][2]
        C1 = prefix(list(map(int, w1)))[-1][2]
        Smax = F(max(C0, C1), P - Q)
        CC = [0]
        for j, t in enumerate(switch):
            CC.append(P * CC[-1] + Q**j * [C0, C1][t])
        Slo = F(CC[-1], P ** len(switch))
        Shi = Slo + Smax * F(Q, P) ** len(switch)
        checked = 0
        beyond = 0
        for c in range(3, 61):
            for u in range(c + 1):
                L = u + c
                while L < len(switch) and switch[L] == switch[L - c]:
                    L += 1
                if 10 * (L - u) < 11 * c or L >= len(switch) - 20:
                    continue
                Cv = (CC[u + c] - P**c * CC[u]) // Q**u
                require(CC[u + c] == P**c * CC[u] + Q**u * Cv, "native carry conductor")
                d = P**u * (P**c - Q**c)
                z = -CC[u] * (P**c - Q**c) - Q**u * Cv
                rho = -CC[L] * pow(P**L, -1, Q**L) % Q**L
                require((d * rho - z) % Q**L == 0, "native terminal source phase")
                rp = F(z, d)
                err = max(abs(Slo + rp), abs(Shi + rp))
                product = d * err / Q**L
                require(
                    product <= 2 * Smax / F(P ** (L - u - c)),
                    "native two-place product",
                )
                checked += 1
                beyond += d >= Q**L
        result.append(
            dict(
                words=[w0, w1],
                P=P,
                Q=Q,
                carries=[C0, C1],
                tail_bound=str(Smax),
                cases=checked,
                beyond_raw_Liouville=beyond,
            )
        )
    assets = HERE.parent.parent / "ordered_cones/evidence/assets"
    fixtures = json.loads((assets / "cone_rows.json").read_text())
    exchange = json.loads((assets / "source31_exchange.json").read_text())
    fixtures.append(dict(m=31, primitive_source_pair=exchange["primitive_source_pair"]))
    for row in fixtures:
        m = row["m"]
        a, b = row["primitive_source_pair"]
        V = a * m + b
        if V:
            K = (abs(V) & -abs(V)).bit_length() - 1
            require(abs(V) >= 2**K, "nonzero dyadic floor on complete source pair")
            require(gcd(abs(a), abs(b)) == 1, "complete primitive source content")
    return dict(families=result, retained_source_pairs=len(fixtures))


def run():
    return dict(
        rigorous_tail=str(TAIL),
        mechanical={k: run_mechanical(k) for k in ["r2", "s3"]},
        actual=actual_checks(),
        fair=fair_counts(),
        mahler=mahler_check(),
        high_drift=high_drift_test(),
        tail_gap=tail_gap_test(),
        native=native_checks(),
    )
