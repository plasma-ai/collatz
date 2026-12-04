"""Finite exact tests of native plane content and paid transitions.

Formal switch tapes and finite ordinary CRT realizers are labelled separately.
No infinite ordinary source is inferred from a finite realizer.
"""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd

from .periodic import actual_tape, det, mechanical, prefix, require

FAMILIES = [("110", "101"), ("1101110", "1110110"), ("11110111000", "11110110100")]


def valuation(n, p):
    require(n != 0, "valuation requires nonzero integer")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def primitive(v):
    g = gcd(gcd(abs(v[0]), abs(v[1])), abs(v[2]))
    require(g > 0, "nonzero projective row")
    sg = 1 if next(t for t in v if t) > 0 else -1
    return tuple(sg * t // g for t in v), g


def cross(x, y):
    return (
        x[1] * y[2] - x[2] * y[1],
        x[2] * y[0] - x[0] * y[2],
        x[0] * y[1] - x[1] * y[0],
    )


def native_data(words, switch):
    ell = len(words[0])
    p = sum(map(int, words[0]))
    P, Q = 3**p, 2**ell
    carries = [prefix(list(map(int, w)))[-1][2] for w in words]
    cs = [carries[t] for t in switch]
    C = [0]
    for j, c in enumerate(cs):
        C.append(P * C[-1] + Q**j * c)
    n = len(switch)
    q = F(Q, P)
    slo = F(C[-1], P**n) + q**n * F(min(carries), P - Q)
    shi = F(C[-1], P**n) + q**n * F(max(carries), P - Q)
    return ell, p, P, Q, carries, cs, C, slo, shi


def candidate_rows(P, Q, switch, C, cmax=45):
    rows = []
    for c in range(3, cmax + 1):
        for u in range(c + 1):
            L = u + c
            while L < len(switch) and switch[L] == switch[L - c]:
                L += 1
            if 10 * (L - u) < 11 * c or L >= len(switch) - 20:
                continue
            Cv = (C[u + c] - P**c * C[u]) // Q**u
            require(
                C[u + c] == P**c * C[u] + Q**u * Cv, "exact native block composition"
            )
            d = P**u * (P**c - Q**c)
            x = (P ** (u + c), P**u * Q**c, -C[u] * (P**c - Q**c) - Q**u * Cv)
            rows.append(dict(u=u, c=c, L=L, x=x, d=d))
    unique = {}
    for row in rows:
        pr, g = primitive(row["x"])
        # Complete row content is a power of three, never two.
        require(g & 1 and 3 ** valuation(g, 3) == g, "whole projective row content")
        key = pr
        if key not in unique or unique[key]["L"] < row["L"]:
            unique[key] = row
    return rows, sorted(unique.values(), key=lambda r: (r["c"], r["u"]))


def native_test(words):
    switch = mechanical("r2", 240)
    ell, p, P, Q, carries, cs, C, slo, shi = native_data(words, switch)
    raw, rows = candidate_rows(P, Q, switch, C)
    H = max(row["L"] for row in rows)
    m = -C[H] * pow(P**H, -1, Q**H) % Q**H
    require(m > 0, "finite positive original source")
    # This ONE ordinary source realizes every tested horizon up to H.
    x = m
    for n in range(H):
        require(
            actual_tape(x, ell) == list(map(int, words[switch[n]])),
            "same-source native words",
        )
        require((P * x + cs[n]) % Q == 0, "native endpoint integer")
        x = (P * x + cs[n]) // Q
    for row in rows:
        require(
            (m * row["d"] - row["x"][2]) % Q ** row["L"] == 0,
            "terminal phase before any content removal",
        )
        require(
            F(min(carries), P - Q)
            <= -F(row["x"][2], row["d"])
            <= F(max(carries), P - Q),
            "periodic native centre has the complete alphabet bounds",
        )

    planes = {}
    zero_planes = {}
    zero_count = cert_count = 0
    # Cheap content-aware ternary repair: shift by a constant native carry.
    # (P-Q)*X3+C0*(X1-X2) has the alphabet difference as a factor.
    C0 = min(carries)
    shift_v = [
        valuation((P - Q) * r["x"][2] + C0 * r["d"], 3)
        if (P - Q) * r["x"][2] + C0 * r["d"]
        else None
        for r in rows
    ]
    enhanced_count = 0
    failed_example = None
    for ids in combinations(range(len(rows)), 3):
        rs = [rows[i] for i in ids]
        normal_raw = cross(rs[0]["x"], rs[1]["x"])
        if normal_raw == (0, 0, 0):
            continue
        normal, _ = primitive(normal_raw)
        dt = det([r["x"] for r in rs])
        K = min(rs[i]["c"] + rs[j]["L"] for i in range(3) for j in range(3) if i != j)
        J = min(
            rs[i]["u"] + rs[i]["c"] + rs[j]["u"]
            for i in range(3)
            for j in range(3)
            if i != j
        )
        D = Q**K * P**J
        require(dt % D == 0, "unreduced determinant divisor")
        ternary_terms = [
            p * (rs[i]["u"] + rs[i]["c"] + rs[j]["u"]) + shift_v[ids[k]]
            for i, j, k in permutations(range(3))
            if shift_v[ids[k]] is not None
        ]
        if ternary_terms:
            Dnew = Q**K * 3 ** max(p * J, min(ternary_terms))
            require(dt % Dnew == 0, "constant-carry column-shift divisor")
        else:
            Dnew = None
            require(dt == 0, "identically zero shifted column")
        errors = [
            max(abs(slo * r["d"] + r["x"][2]), abs(shi * r["d"] + r["x"][2]))
            for r in rs
        ]
        bound = sum(
            (
                rs[i]["x"][0] * rs[j]["x"][1] * errors[k]
                for i, j, k in permutations(range(3))
            ),
            F(0),
        )
        require(abs(dt) <= bound, "real determinant enclosure")
        if dt == 0:
            zero_count += 1
            zero_planes.setdefault(normal, set()).update(ids)
        elif failed_example is None:
            failed_example = dict(
                profiles=[(r["u"], r["c"], r["L"]) for r in rs],
                sign=1 if dt > 0 else -1,
            )
        if bound < D:
            require(dt == 0, "strict determinant forcing")
            cert_count += 1
            planes.setdefault(normal, set()).update(ids)
        if Dnew is None or bound < Dnew:
            require(dt == 0, "strict shifted determinant forcing")
            enhanced_count += 1

    # Every primitive plane through a row retains its finite-source obligation.
    cutoff_checks = 0
    plane_examples = []
    for normal, ids in zero_planes.items():
        alpha, beta, gamma = normal
        U = alpha + gamma * m
        for i in ids:
            r = rows[i]
            require(U % Q ** r["c"] == 0, "primitive plane source cutoff")
            if U:
                require(r["c"] <= valuation(U, 2) // ell, "finite v2 cutoff")
            else:
                require(
                    (beta - gamma * m) % Q ** (r["L"] - r["c"]) == 0,
                    "zero-source plane has terminal debit",
                )
            cutoff_checks += 1
        if len(plane_examples) < 3:
            plane_examples.append(
                dict(
                    normal=list(normal),
                    min_c=min(rows[i]["c"] for i in ids),
                    max_c=max(rows[i]["c"] for i in ids),
                    source_cutoff=valuation(U, 2) // ell if U else None,
                )
            )

    # Distinct planes meeting one exact row pay a Farey-type integer jump.
    transitions = []
    plist = list(zero_planes.items())
    for (n, si), (np, sj) in combinations(plist, 2):
        shared = si & sj
        if not shared or n[2] * np[2] == 0:
            continue
        for i in shared:
            r = rows[i]
            alpha, beta, gamma = n
            ap, bp, gp = np
            da, db = gp * alpha - gamma * ap, gp * beta - gamma * bp
            require(da % Q ** r["c"] == 0, "shared-row transition numerator")
            t = da // Q ** r["c"]
            require(
                t != 0 and db == -t * P ** r["c"], "two coordinate transition content"
            )
            U, Up = alpha + gamma * m, ap + gp * m
            require(
                gp * U - gamma * Up == t * Q ** r["c"],
                "source terms retained then cancel in jump",
            )
            require(
                F(U, gamma) - F(Up, gp) == F(t * Q ** r["c"], gamma * gp),
                "exact normalized transition",
            )
            transitions.append(
                dict(c=r["c"], u=r["u"], L=r["L"], t_bitlength=abs(t).bit_length())
            )

    # Dense-prefix normal equals a periodic-source certificate, INCLUDING content.
    dual = 0
    for h in range(1, 20):
        for k in range(h + 1, h + 10):
            d = k - h
            Cv = (C[k] - P**d * C[h]) // Q**h
            Dp = P**d - Q**d
            Fp = Dp * C[h] + Q**h * Cv
            expected = (-Fp, P**h * Cv, -(P**h) * Dp)
            cr = cross((P**h, Q**h, -C[h]), (P**k, Q**k, -C[k]))
            require(
                cr == tuple(Q**h * t for t in expected), "prefix/periodic duality exact"
            )
            g_pair = gcd(Fp, P**h * Dp)
            require(
                g_pair == gcd(g_pair, P**h * Cv),
                "pair and full normal have equal content",
            )
            dual += 1

    # Exact switch transport with original ordinary source and terminal term.
    vs = []
    thetas = []
    normal_rows = []
    nu3 = valuation(abs(carries[0] - carries[1]), 3)
    nu2 = valuation(abs(carries[0] - carries[1]), 2)
    require(nu3 < p and nu2 < ell, "native switch valuations below block conductors")
    previous_switch = None
    reset_checks = 0
    forward_checks = 0
    x = m
    for n in range(H):
        a = P**n * (P - Q)
        b = (P - Q) * C[n] + Q**n * cs[n]
        xn = (P * x + cs[n]) // Q
        V = a * m + b
        require(
            V == Q ** (n + 1) * (xn - x) and xn > x, "positive whole source switch row"
        )
        if n and cs[n] != cs[n - 1]:
            previous_switch = n
        g = gcd(a, b)
        require(
            P**n * cs[n] % g == 0,
            "third normal coordinate shares the whole source content",
        )
        v3_expected = (
            p * n if previous_switch is None else nu3 + p * (n - previous_switch)
        )
        require(
            g == gcd(P - Q, cs[n]) * 3**v3_expected,
            "exact whole-content reset at a native switch",
        )
        normal = (b // g, -(P**n) * cs[n] // g, a // g)
        require(
            gcd(gcd(abs(normal[0]), abs(normal[1])), abs(normal[2])) == 1,
            "complete normal primitive after reset",
        )
        normal_rows.append(normal)
        reset_checks += 1
        next_switch = next((k for k in range(n + 1, H) if cs[k] != cs[n]), None)
        if next_switch is not None:
            require(
                valuation(V, 2) == ell * next_switch + nu2,
                "full forward terminal phase at departure",
            )
            if previous_switch is not None:
                bank = (
                    F(P - Q, gcd(P - Q, cs[n]) * 3**nu3)
                    * P**previous_switch
                    * (m + F(max(carries), P - Q))
                )
                require(
                    2**nu2 * Q**next_switch <= bank,
                    "two-sided single-pole source price",
                )
            forward_checks += 1
        vs.append(V)
        thetas.append(F(b, a))
        x = xn
    q = F(Q, P)
    for n in range(H - 1):
        require(
            vs[n + 1] - P * vs[n] == Q ** (n + 1) * (cs[n + 1] - cs[n]),
            "whole source row transition",
        )
        require(
            thetas[n + 1] - thetas[n] == q ** (n + 1) * F(cs[n + 1] - cs[n], P - Q),
            "ordered weighted switch telescope",
        )
        if cs[n + 1] == cs[n]:
            require(
                normal_rows[n + 1] == normal_rows[n],
                "same carry preserves entire primitive plane",
            )
        else:
            normal, np = normal_rows[n : n + 2]
            da = np[2] * normal[0] - normal[2] * np[0]
            require(da % Q ** (n + 1) == 0, "dense prefix plane integer transition")
            g0 = gcd(P**n * (P - Q), (P - Q) * C[n] + Q**n * cs[n])
            g1 = gcd(
                P ** (n + 1) * (P - Q), (P - Q) * C[n + 1] + Q ** (n + 1) * cs[n + 1]
            )
            require(
                F(da, Q ** (n + 1)) == F((cs[n] - cs[n + 1]) * P**n * (P - Q), g0 * g1),
                "integer jump with both full contents paid",
            )
    signed = sum(
        (q ** (n + 1) * F(cs[n + 1] - cs[n], P - Q) for n in range(H - 1)), F(0)
    )
    require(thetas[-1] - thetas[0] == signed, "terminal boundary retained")
    variation = sum(
        (q ** (n + 1) * F(abs(cs[n + 1] - cs[n]), P - Q) for n in range(H - 1)), F(0)
    )
    var_bound = F(max(carries) - min(carries), P - Q) * q / (1 - q)
    require(variation <= var_bound, "all-switch absolute variation geometric bound")
    quarter_majorant = sum(
        (
            F(P, Q) ** (n // 4 + 1) * abs(thetas[n + 1] - thetas[n])
            for n in range(H - 1)
        ),
        F(0),
    )
    quarter_bound = (
        F(max(carries) - min(carries), P - Q) * (1 + q + q * q + q**3) / (1 - q**3)
    )
    require(
        quarter_majorant <= quarter_bound,
        "quarter-weight variation has a finite rational majorant",
    )

    return dict(
        words=words,
        P=P,
        Q=Q,
        raw=len(raw),
        points=len(rows),
        zero_triples=zero_count,
        zero_planes=len(zero_planes),
        certified=cert_count,
        shifted_certified=enhanced_count,
        certified_planes=len(planes),
        vertical_zero_planes=sum(n[2] == 0 for n in zero_planes),
        vertical_certified_planes=sum(n[2] == 0 for n in planes),
        largest_plane=max(len(ids) for ids in zero_planes.values()),
        finite_source=dict(H=H, bitlength=m.bit_length()),
        finite_plane_cutoff_checks=cutoff_checks,
        plane_examples=plane_examples,
        nonzero_example=failed_example,
        transition_count=len(transitions),
        transition_examples=transitions[:3],
        prefix_duality_checks=dual,
        switch_telescope_checks=H - 1,
        whole_content_reset_checks=reset_checks,
        forward_terminal_checks=forward_checks,
        variation=float(variation),
        variation_bound=float(var_bound),
        quarter_variation_majorant=float(quarter_majorant),
        quarter_variation_bound=float(quarter_bound),
    )


def fixed_sources_and_small_transition():
    out = []
    for m in [27, 31]:
        ps = prefix(actual_tape(m, 420))
        count = 0
        for h in range(200):
            Ph, Ch = ps[h][1:3]
            for d in range(1, 13):
                k = h + d
                Pb = ps[k][1] // Ph
                if Pb <= 2**d:
                    continue
                Cv = (ps[k][2] - Pb * Ch) // 2**h
                D = Pb - 2**d
                Fc = D * Ch + 2**h * Cv
                raw = cross((Ph, 2**h, -Ch), (ps[k][1], 2**k, -ps[k][2]))
                require(
                    raw == tuple(2**h * t for t in (-Fc, Ph * Cv, -Ph * D)),
                    "variable-parity full-prefix duality",
                )
                g = gcd(Fc, Ph * D)
                require(
                    g == gcd(g, Ph * Cv),
                    "actual expanding segment whole normal content",
                )
                V = (Ph * D * m + Fc) // g
                require(
                    (Ph * D * m + Fc) % g == 0 and V > 0,
                    "actual primitive source price",
                )
                count += 1
        out.append(dict(m=m, expanding_segment_pairs=count))
    m = 121
    words = ["101", "101", "110"]
    require(
        actual_tape(m, 9) == list(map(int, "".join(words))),
        "one ordinary source 121 realizes three native blocks",
    )
    rows = [(9, 8, -7), (81, 64, -119), (729, 512, -1391)]
    n = (7, -7, 1)
    np = (439, -405, 81)
    require(
        all(sum(a * b for a, b in zip(n, row)) == 0 for row in rows[:2]),
        "first exact plane",
    )
    require(
        all(sum(a * b for a, b in zip(np, row)) == 0 for row in rows[1:]),
        "second exact plane",
    )
    require(det(rows) == -9216, "one shared point does not force plane equality")
    require(
        n[0] + n[2] * m == 128 and np[0] + np[2] * m == 10240,
        "same source retained in both normals",
    )
    require(np[2] * n[0] - n[2] * np[0] == 2 * 64, "nonzero transition t=2")
    # Wedge identity prices the dual transition by exactly the old determinant.
    cr0, cr1 = cross(rows[0], rows[1]), cross(rows[1], rows[2])
    require(
        cross(cr0, cr1) == tuple(det(rows) * z for z in rows[1]),
        "dual transition determinant identity",
    )
    znormal = (-121, 137, 1)
    require(
        sum(a * b for a, b in zip(znormal, rows[0])) == 0
        and znormal[0] + m * znormal[2] == 0,
        "zero-source normal needs a separate real bound",
    )
    require(
        9 * (m + 5) <= 8 * (137 + 5) and 9**2 * (m + 5) > 8**2 * (137 + 5),
        "zero-source plane real cutoff permits period one but excludes periods at least two",
    )
    require(
        actual_tape(5, 60, inj=-1) == [1, 1, 0] * 20, "minus control positive cycle"
    )
    require(
        actual_tape(-5, 60) == [1, 1, 0] * 20,
        "same minus control at its plus-map source",
    )
    require(
        5 + 1 * (-5) == 0 and -5 - 1 * (-5) == 0,
        "minus cycle passes both zero-source plane obligations",
    )
    return dict(
        fixed=out,
        one_point_example=dict(
            m=m,
            words=words,
            normal=n,
            next_normal=np,
            determinant=-9216,
            source_values=[128, 10240],
            binary_cutoffs=[7, 11],
            transition_t=2,
        ),
    )


def constant_prefix_cutoffs():
    out = []
    for words in FAMILIES:
        ell, p, P, Q, carries, _, _, _, _ = native_data(words, [0])
        C = carries[0]
        g = gcd(C, P - Q)
        normal = (C // g, -C // g, (P - Q) // g)
        for H in [22, 55, 100]:
            m = -C * pow(P - Q, -1, Q**H) % Q**H
            U = normal[0] + normal[2] * m
            cutoff = valuation(U, 2) // ell
            require(cutoff >= H, "constant-prefix finite phase")
            # The first complete block where this word fails is the exact cutoff.
            x = m
            n = 0
            while (P * x + C) % Q == 0:
                x = (P * x + C) // Q
                n += 1
            require(n == cutoff, "plane cutoff equals literal native block departure")
            out.append(dict(words=words, H=H, cutoff=cutoff, m_bits=m.bit_length()))
    return out


def mahler_switch_control():
    P, Q = 3, 2
    m = x = 1
    cs = []
    xs = [x]
    for _ in range(220):
        c = x & 1
        cs.append(c)
        x = (P * x + c) // Q
        xs.append(x)
    require(xs[-1] > 10**30, "actual positive expanding control")
    C = 0
    poles = []
    for n, c in enumerate(cs):
        a = P**n * (P - Q)
        b = (P - Q) * C + Q**n * c
        require(
            a * m + b == Q ** (n + 1) * (xs[n + 1] - xs[n]), "control whole source row"
        )
        poles.append(F(b, a))
        C = P * C + Q**n * c
    q = F(Q, P)
    for n in range(len(poles) - 1):
        require(
            poles[n + 1] - poles[n] == q ** (n + 1) * (cs[n + 1] - cs[n]),
            "control exact switch identity",
        )
    # Use exponent 1/2 for a rational upper bound on the requested 1/4 weight:
    # lambda^(n/4) <= lambda^(n/2), so geometric summability follows for both.
    variation = sum((abs(poles[n + 1] - poles[n]) for n in range(len(poles) - 1)), F(0))
    require(variation <= 2, "actual expanding control has bounded switch variation")
    weighted_majorant = sum(
        (
            F(3, 2) ** (n // 4 + 1) * abs(poles[n + 1] - poles[n])
            for n in range(len(poles) - 1)
        ),
        F(0),
    )
    require(
        weighted_majorant <= F(65, 19),
        "expanding control retains bounded quarter-weight variation",
    )
    require(
        F(3, 2) ** 55 > 10**9,
        "control quarter-homogeneous weight already exceeds a billion",
    )
    return dict(
        m=m,
        H=len(cs),
        final_bits=xs[-1].bit_length(),
        switches=sum(cs[n + 1] != cs[n] for n in range(len(cs) - 1)),
        unweighted_variation=float(variation),
        bound=2,
        quarter_majorant=float(weighted_majorant),
        quarter_bound=str(F(65, 19)),
    )


def run():
    return dict(
        native=[native_test(w) for w in FAMILIES],
        constant_cutoffs=constant_prefix_cutoffs(),
        mahler=mahler_switch_control(),
        fixed_sources=fixed_sources_and_small_transition(),
    )
