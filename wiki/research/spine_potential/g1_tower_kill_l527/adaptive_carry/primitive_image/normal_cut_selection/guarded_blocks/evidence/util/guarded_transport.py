"""Simultaneous congruence guards and full integral lifts."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import gcd, lcm
import json

HERE = OUT
import basis_transport as BT

J, ex, cs = BT.J, BT.ex, BT.cs


def v2(x):
    x = abs(int(x))
    _require(x, "x")
    return (x & -x).bit_length() - 1


def guarded_chart(S):
    P, paid_meta = BT.exact_chart(S)
    w, v = P["U"]
    a, b = (w[0] % 3, v[0] % 3)
    if a:
        t = next((t for t in (-1, 0, 1) if (b + 2 * t * a) % 3 == 0))
        R = [[1, 2 * t], [0, 1]]
        witnesses = ((3, 1), (3, -1))
    else:
        _require(b, "b")
        R = [[1, -2], [2, -3]]
        witnesses = ((3, 1), (3, 2))
    Umat = J.matmul(J.cols_to_mat(P["U"]), R)
    U = tuple((tuple((Umat[i][j] for i in range(2))) for j in range(2)))
    _require(cs.combine.det(*U) == 1, "cs.combine.det(*U) == 1")
    _require(U[0][0] & 1 and U[1][0] % 6 == 0, "U[0][0] & 1 and U[1][0] % 6 == 0")
    T = ex.precompose(S["latticeT"], U)
    sigma_raw = F(S["denom"], S["pair_gain"])
    _require(ex.norm(T, (1, 0)) <= 5 * sigma_raw, "ex.norm(T, (1, 0)) <= 5 * sigma_raw")
    _require(ex.norm(T, (0, 1)) <= 8 * sigma_raw, "ex.norm(T, (0, 1)) <= 8 * sigma_raw")
    coeffs = tuple((tuple((cs.dot(row, c) for row in Umat)) for c in witnesses))
    _require(cs.combine.det(*coeffs), "cs.combine.det(*coeffs)")
    for c in coeffs:
        _require(
            c[0] & 1 and c[0] % 3 == 0 and c[1] % 3,
            "c[0] & 1 and c[0] % 3 == 0 and c[1] % 3",
        )
        _require(gcd(*c) == 1, "gcd(*c) == 1")
        z = (c[0], (1 << S["H"]) * c[1] - S["rho"] * c[0])
        _require(
            gcd(*z) == 1 and z[0] % 3 == 0 and z[1] % 3,
            "gcd(*z) == 1 and z[0] % 3 == 0 and z[1] % 3",
        )
        _require(
            ex.norm(S["latticeT"], c) <= 7 * sigma_raw,
            "ex.norm(S['latticeT'], c) <= 7 * sigma_raw",
        )
        if S["M"] is not None:
            _require(z[0] * S["M"] + z[1] != 0, "z[0] * S['M'] + z[1] != 0")
    out = dict(S, U=U, chartT=T, coeffs=coeffs)
    checks = ex.full_lift_checks(out)
    meta = dict(
        paid=paid_meta,
        correction=R,
        U_hex=[[hex(x) for x in col] for col in U],
        pair_cost_over_sigma=[
            str(ex.norm(S["latticeT"], c) / sigma_raw) for c in coeffs
        ],
        full_lifts=checks,
    )
    return (out, meta)


def image_data(S):
    """Saturated coefficient basis and its complete image, at one normal cut."""
    rows = cs.module(S["f"], S["N"])
    n = S["n"]
    basis = J.integral.saturated(
        *(tuple((int(row[0][i]) for i in range(n + 1))) for row in rows)
    )
    weights = [2**i * 3 ** (n - i) for i in range(n + 1)]
    images = []
    for P in basis:
        B = [
            sum((P[i] * S["f"].get(j - i, 0) for i in range(j + 1)))
            for j in range(n + 1)
        ]
        _require(
            all(
                (
                    sum((P[i] * S["f"].get(j - i, 0) for i in range(n + 1))) == 0
                    for j in range(n + 1, S["N"])
                )
            ),
            "all((sum((P[i] * S['f'].get(j - i, 0) for i in range(n + 1))) == 0 for j in range(n + 1, S['N'])))",
        )
        a = cs.dot(P, weights)
        images.append((a, a + cs.dot(B, weights)))
    return (basis, images, weights)


def lift_record(S, z, data):
    basis, images, weights = data
    determinant = cs.combine.det(*images)
    alpha = F(cs.combine.det(z, images[1]), determinant)
    beta = F(cs.combine.det(images[0], z), determinant)
    P = [alpha * basis[0][i] + beta * basis[1][i] for i in range(S["n"] + 1)]
    L = lcm(*(p.denominator for p in P))
    _require(
        L == lcm(alpha.denominator, beta.denominator),
        "L == lcm(alpha.denominator, beta.denominator)",
    )
    pp = [int(L * p) for p in P]
    bp = [
        sum((pp[i] * S["f"].get(j - i, 0) for i in range(j + 1)))
        for j in range(S["n"] + 1)
    ]
    image = (cs.dot(pp, weights), cs.dot(pp, weights) + cs.dot(bp, weights))
    _require(
        image == cs.scale(z, L) and gcd(*image) == L,
        "image == cs.scale(z, L) and gcd(*image) == L",
    )
    h1 = F(cs.dot([abs(p) for p in pp], weights), L)
    _require(h1 == J.norms.cost(S, z), "h1 == J.norms.cost(S, z)")
    value = z[0] * S["src"] + z[1]
    nu = None if value == 0 else v2(value % (1 << S["prec"]))
    delta = v2(L)
    exponent = min(S["H"], nu if nu is not None else S["H"]) + delta - S["N"]
    G0 = F(2) ** (S["N"] - delta) / h1
    GH = F(2) ** min(S["H"], nu if nu is not None else S["H"]) / h1
    _require(GH / G0 == F(2) ** exponent, "GH / G0 == F(2) ** exponent")
    _require(exponent >= 0, "exponent >= 0")
    return dict(
        pair_hex=[hex(t) for t in z],
        h1_hex=[hex(h1.numerator), hex(h1.denominator)],
        content_hex=hex(L),
        delta=delta,
        nu=nu,
        horizon=S["H"],
        guard=z[0] % 3 == 0 and z[1] % 3 != 0,
        odd_slope=bool(z[0] & 1),
        actual_root=nu is None,
        gain_ratio_exponent=exponent,
        log_G0=J.lg(G0),
        log_GH=J.lg(GH),
    )


def frontier_delta(S, data):
    _, images, _ = data
    c = min((v2(x) for z in images for x in z if x))
    I = [tuple((x >> c for x in z)) for z in images]
    if not any((z[0] & 1 for z in I)):
        return dict(common_two=c, odd_slope_after_common_removal=False)
    z1 = next((z for z in I if z[0] & 1))
    r = v2(cs.combine.det(*I))
    rhoI = -z1[1] * pow(z1[0], -1, 1 << r) % (1 << r)
    agreement_bits = min(r, S["H"])
    diff = (rhoI - S["rho"]) % (1 << agreement_bits)
    tau = v2(diff) if diff else None
    fixed = c + r - tau if tau is not None else c if S["H"] >= r else None
    records = []
    coeffs = list(S["coeffs"])
    coeffs += [
        (a, b)
        for a in (-9, -3, -1, 1, 3, 9)
        for b in (-2, -1, 0, 1, 2)
        if gcd(a, b) == 1
    ]
    for a, b in coeffs:
        z = (a, (1 << S["H"]) * b - S["rho"] * a)
        rec = lift_record(S, z, data)
        contact = (a * rhoI + z[1]) % (1 << r)
        t = v2(contact) if contact else r
        formula = c + r - min(t, r)
        _require(rec["delta"] == formula, "rec['delta'] == formula")
        if fixed is not None:
            _require(rec["delta"] == fixed, "rec['delta'] == fixed")
        records.append(rec)
    return dict(
        common_two=c,
        odd_slope_after_common_removal=True,
        intrinsic_precision=r,
        horizon=S["H"],
        first_disagreement=tau,
        fixed_frontier_delta=fixed,
        delta_range=[
            min((q["delta"] for q in records)),
            max((q["delta"] for q in records)),
        ],
        samples=records,
    )


def shear_tests():
    count = 0
    for H in (1, 2, 5):
        for rho in range(6):
            for c in (-1, 0, 1):
                for w1 in (3, 9):
                    for w2 in (1, 2, 4, 5):
                        a = w1 + 6 * c * w2
                        b = -rho * a + (1 << H) * w2
                        _require(
                            a & 1 and a % 3 == 0 and b % 3 and (gcd(a, b) == 1),
                            "a & 1 and a % 3 == 0 and b % 3 and (gcd(a, b) == 1)",
                        )
                        _require(
                            (a * rho + b) % (1 << H) == 0,
                            "(a * rho + b) % (1 << H) == 0",
                        )
                        count += 1
    _require(count == 432, "count == 432")
    return count


def seed27_cut():
    setup0, orbit0 = (J.norms.setup, cs.orbit_coefficients)

    def setup(_, N):
        cs.orbit_coefficients = lambda M, K: orbit0(27, K)
        try:
            S = setup0("seed7", N)
        finally:
            cs.orbit_coefficients = orbit0
        S["M"] = S["src"] = 27
        S["width"] = None
        return S

    J.norms.setup = setup
    try:
        return ex.setup("seed27", 48)
    finally:
        J.norms.setup = setup0


def interface_examples(cuts):
    import interface

    interface.OUT = OUT
    results = []
    for kind, n in [("seed27", 24), ("tm", 200)]:
        interface.run(kind, n)
        row = json.loads((HERE / f"interface_{kind}_{n}.json").read_text())
        S = cuts[kind, 2 * n]
        data = image_data(S)
        z = tuple((int(x, 16) for x in row["primitive_guard"]["full_x_pair_hex"]))
        rec = lift_record(S, z, data)
        _require(rec["guard"], "rec['guard']")
        frontier = tuple(
            (int(x, 16) for x in row["source_frontier"]["guarded_x_pair_hex"])
        )
        front = lift_record(S, frontier, data)
        results.append(
            dict(
                kind=kind,
                n=n,
                primitive_character=rec,
                root_excluded_frontier=front,
                first_frontier_is_root=row["source_frontier"]["first_is_actual_root"],
            )
        )
        print(
            "interface",
            kind,
            {
                k: rec[k]
                for k in (
                    "delta",
                    "nu",
                    "horizon",
                    "gain_ratio_exponent",
                    "log_G0",
                    "log_GH",
                )
            },
            flush=True,
        )
    return results


def run():
    cuts_by_key = {}
    rows = []
    for kind, Ns in [
        ("tm", [100, 200, 400]),
        ("burst", [88, 120, 200]),
        ("seed63728127", [80, 160, 320]),
    ]:
        cuts = J.cuts_for(kind, Ns)
        guarded = []
        metas = []
        for S in cuts:
            cuts_by_key[kind, S["N"]] = S
            P, meta = guarded_chart(S)
            meta.update(
                N=S["N"],
                n=S["n"],
                H=S["H"],
                pair_gain_bits=J.lg(S["pair_gain"]),
                image_delta=frontier_delta(P, image_data(P)),
            )
            guarded.append(P)
            metas.append(meta)
            print(
                "chart",
                kind,
                S["N"],
                "delta",
                meta["image_delta"]["delta_range"],
                "H,r",
                S["H"],
                meta["image_delta"]["intrinsic_precision"],
                flush=True,
            )
        comps = []
        for old, new in zip(guarded, guarded[1:]):
            C = ex.operator(old["chartT"], new["chartT"])[0] * F(
                old["denom"], new["denom"]
            )
            invdelta = ex.operator(old["chartT"], [(1, 0), (0, 1)])[0] * old["denom"]
            bound = 8 * invdelta / new["pair_gain"]
            _require(C <= bound, "C <= bound")
            if kind == "seed63728127":
                _require(
                    C * new["pair_gain"] / old["pair_gain"] > 1,
                    "both specified actual-seed transport slacks strictly exceed one",
                )
            dh = new["H"] - old["H"]
            k = (new["rho"] - old["rho"]) // (1 << old["H"])
            R = [[1, 0], [-k, 1 << dh]]
            S = J.matmul(
                J.matmul(J.inv_unimodular(old["U"]), R), J.cols_to_mat(new["U"])
            )
            _require(
                S[0][1] % 6 == 0 and S[0][0] & 1, "S[0][1] % 6 == 0 and S[0][0] & 1"
            )
            _require(
                abs(S[0][0] * S[1][1] - S[0][1] * S[1][0]) == 1 << dh,
                "abs(S[0][0] * S[1][1] - S[0][1] * S[1][0]) == 1 << dh",
            )
            stretch = ex.operator(old["chartT"], J.precompose_mat(old["chartT"], S))[0]
            phi_max = ex.operator(old["T"], new["T"])[0] * F(old["scale"], new["scale"])
            phi_min = 1 / (
                ex.operator(new["T"], old["T"])[0] * F(new["scale"], old["scale"])
            )
            _require(
                phi_min * stretch / (1 << dh) <= C <= phi_max * stretch / (1 << dh),
                "phi_min * stretch / (1 << dh) <= C <= phi_max * stretch / (1 << dh)",
            )
            if old["M"] is not None and 1 << old["H"] > old["M"]:
                _require(
                    old["rho"] == new["rho"] == old["M"] and k == 0,
                    "old['rho'] == new['rho'] == old['M'] and k == 0",
                )
                _require(
                    old["pair_gain"] / J.norms.gamma(new, old["M"])[0] <= C,
                    "old['pair_gain'] / J.norms.gamma(new, old['M'])[0] <= C",
                )
            gram_k = ex.gram_certificate(old, new, C)
            comps.append(
                dict(
                    oldN=old["N"],
                    newN=new["N"],
                    C=[hex(C.numerator), hex(C.denominator)],
                    log_C=J.lg(C),
                    log_paid_bound=J.lg(bound),
                    gram_k=gram_k,
                    transport_hex=[[hex(x) for x in row] for row in S],
                )
            )
            print(
                "block",
                kind,
                old["N"],
                new["N"],
                J.lg(C),
                J.lg(bound),
                "Gram k",
                gram_k,
                flush=True,
            )
        rows.append(dict(kind=kind, charts=metas, blocks=comps))
    cuts_by_key["seed27", 48] = seed27_cut()
    S = cuts_by_key["seed27", 48]
    P, meta = guarded_chart(S)
    meta.update(N=48, n=24, H=S["H"], image_delta=frontier_delta(P, image_data(P)))
    rows.append(dict(kind="seed27", charts=[meta], blocks=[]))
    examples = interface_examples(cuts_by_key)
    result = dict(shear_count=shear_tests(), families=rows, interfaces=examples)
    (HERE / "guarded_transport.json").write_text(json.dumps(result, indent=2) + "\n")
