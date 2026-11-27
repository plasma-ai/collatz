"""Block variation: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import lcm
import json

HERE = OUT
import guarded_transport as G
import deep_blocks as DB

J, ex, cs = G.J, G.ex, G.cs


def signed_matrix(S):
    basis, images, w = G.image_data(S)
    det = cs.combine.det(*images)
    out = []
    for i in range(S["n"] + 1):
        out.append(
            (
                F(
                    w[i] * (basis[0][i] * images[1][1] - basis[1][i] * images[0][1]),
                    det,
                ),
                F(
                    w[i] * (-basis[0][i] * images[1][0] + basis[1][i] * images[0][0]),
                    det,
                ),
            )
        )
    scale = lcm(*(x.denominator for r in out for x in r))
    T = [tuple((int(x * scale) for x in row)) for row in out]
    _require(
        tuple((sum((row[j] for row in T)) for j in range(2))) == (scale, 0),
        "tuple((sum((row[j] for row in T)) for j in range(2))) == (scale, 0)",
    )
    for z in ((1, 0), (0, 1), (3, -5)):
        _require(
            F(ex.norm(T, z), scale) == J.norms.cost(S, z),
            "F(ex.norm(T, z), scale) == J.norms.cost(S, z)",
        )
    return (T, scale)


def one_sign_cone(rows):
    nonzero = [r for r in rows if any(r)]
    if not nonzero:
        return True
    for a, b in nonzero:
        z = (b, -a)
        vals = [cs.dot(r, z) for r in nonzero]
        if all((x >= 0 for x in vals)) or all((x <= 0 for x in vals)):
            return True
    return False


def correction(old, new):
    A, da = signed_matrix(old)
    B, db = signed_matrix(new)
    n, m = (old["n"], new["n"])
    r = m - n
    _require(r > 0, "r > 0")
    scale = lcm(da, db)
    A = [(0, 0)] * r + [cs.scale(row, scale // da) for row in A]
    B = [cs.scale(row, scale // db) for row in B]
    R = [cs.add(b, a, -1) for a, b in zip(A, B)]
    _require(
        tuple((sum((row[j] for row in R)) for j in range(2))) == (0, 0),
        "tuple((sum((row[j] for row in R)) for j in range(2))) == (0, 0)",
    )
    sums = []
    current = (0, 0)
    for row in R[:-1]:
        current = cs.add(current, row, 1)
        sums.append(current)
    weights = [2**i * 3 ** (m - i) for i in range(m + 1)]
    C = [
        tuple((-F(x, 2 * scale * weights[i]) for x in row))
        for i, row in enumerate(sums)
    ]
    for col in range(2):
        cp = [row[col] for row in C]
        for j in range(m + 1):
            rc = 3 * (cp[j - 1] if j else 0) - 2 * (cp[j] if j < m else 0)
            _require(
                rc == F(R[j][col], scale * weights[j]),
                "rc == F(R[j][col], scale * weights[j])",
            )
        for j in range(m, n + m):
            _require(
                sum((cp[i] * new["f"].get(j - i, 0) for i in range(m))) == 0,
                "sum((cp[i] * new['f'].get(j - i, 0) for i in range(m))) == 0",
            )
    e = ex.operator(old["T"], R)[0] * F(old["scale"], scale)
    crude = ex.operator(old["T"], [cs.scale(row, 2) for row in sums])[0] * F(
        old["scale"], scale
    )
    phi = ex.operator(old["T"], new["T"])[0] * F(old["scale"], new["scale"])
    _require(
        abs(phi - e) <= 1 and phi <= 1 + e and (e <= crude),
        "abs(phi - e) <= 1 and phi <= 1 + e and (e <= crude)",
    )
    return dict(
        E=e,
        crude=crude,
        phi=phi,
        R=R,
        sums=sums,
        scale=scale,
        one_sign_correction=one_sign_cone(sums),
    )


def record(kind, old, new, meta):
    a, _ = G.guarded_chart(old)
    b, _ = G.guarded_chart(new)
    co = correction(old, new)
    dh = b["H"] - a["H"]
    k = (b["rho"] - a["rho"]) // (1 << a["H"])
    R = [[1, 0], [-k, 1 << dh]]
    Sm = J.matmul(J.matmul(J.inv_unimodular(a["U"]), R), J.cols_to_mat(b["U"]))
    stretch = ex.operator(a["chartT"], J.precompose_mat(a["chartT"], Sm))[0]
    actual = ex.operator(a["chartT"], b["chartT"])[0] * F(a["denom"], b["denom"])
    bound = (1 + co["E"]) * stretch / (1 << dh)
    _require(actual <= bound, "actual <= bound")
    phys = [(u[0], (1 << b["H"]) * u[1] - b["rho"] * u[0]) for u in b["U"]]
    coupled_R = ex.precompose(co["R"], phys)
    e_joint = ex.operator(a["chartT"], coupled_R)[0] * F(
        a["denom"], co["scale"] * (1 << b["H"])
    )
    source = stretch / (1 << dh)
    coupled_bound = source + e_joint
    _require(
        abs(source - e_joint) <= actual <= coupled_bound <= bound,
        "abs(source - e_joint) <= actual <= coupled_bound <= bound",
    )
    _require(Sm[0][1] % 6 == 0 and Sm[0][0] & 1, "Sm[0][1] % 6 == 0 and Sm[0][0] & 1")
    sigma_ratio = a["pair_gain"] / b["pair_gain"]
    _require(actual >= sigma_ratio, "actual >= sigma_ratio")
    samples = []
    for w in b["coeffs"]:
        z = (w[0], (1 << b["H"]) * w[1] - b["rho"] * w[0])
        tv = F(ex.norm(co["R"], z), co["scale"])
        crude = F(2 * ex.norm(co["sums"], z), co["scale"])
        samples.append(
            dict(
                variation_over_crude=float(tv / crude),
                correction_over_old_norm=float(tv / J.norms.cost(a, z)),
            )
        )
    out = dict(
        kind=kind,
        oldN=a["N"],
        newN=b["N"],
        oldH=a["H"],
        newH=b["H"],
        log_E=J.lg(co["E"]),
        log_crude=J.lg(co["crude"]),
        log_phi=J.lg(co["phi"]),
        log_stretch=J.lg(stretch),
        log_C=J.lg(actual),
        log_paid_variation_bound=J.lg(bound),
        log_source_cost=J.lg(source),
        log_coupled_correction=J.lg(e_joint),
        log_coupled_bound=J.lg(coupled_bound),
        gram_k=ex.gram_certificate(a, b, actual),
        log_pair_gain_change=J.lg(b["pair_gain"] / a["pair_gain"]),
        log_exact_slack=J.lg(actual / sigma_ratio),
        one_sign_correction=co["one_sign_correction"],
        exact_C=[hex(actual.numerator), hex(actual.denominator)],
        exact_coupled=[hex(coupled_bound.numerator), hex(coupled_bound.denominator)],
        exact_separated=[hex(bound.numerator), hex(bound.denominator)],
        pair_gain_ratio=[hex(sigma_ratio.denominator), hex(sigma_ratio.numerator)],
        exact_E=[hex(co["E"].numerator), hex(co["E"].denominator)],
        transport_hex=[[hex(x) for x in row] for row in Sm],
        guarded_samples=samples,
        full_lifts=[ex.full_lift_checks(s) for s in (a, b)],
        **meta,
    )
    print(
        kind,
        a["N"],
        b["N"],
        "C",
        round(out["log_C"], 5),
        "variation bound",
        round(out["log_paid_variation_bound"], 5),
        "coupled",
        round(out["log_coupled_bound"], 5),
        "TV saving",
        round(out["log_crude"] - out["log_E"], 5),
        "one sign",
        out["one_sign_correction"],
        flush=True,
    )
    return out


def run():
    out = []
    for kind, indices in [("tm", (12, 20)), ("burst", (4, 6)), ("logburst", (4, 6))]:
        word, anchors = DB.make_word(kind)
        Nmax = anchors[max(indices) + 1]["J"] + 100
        f = cs.word_coefficients(word, Nmax + 1)
        schedule = J.B8.normal_schedule(f, Nmax)
        for i in indices:
            left = max((N for N in schedule if N <= anchors[i]["J"] - 2))
            right = min((N for N in schedule if N >= anchors[i + 1]["J"] + 2))
            a, b = (DB.setup(word, left), DB.setup(word, right))
            _require(
                a["H"] <= anchors[i]["t"] and b["H"] >= anchors[i + 1]["t"],
                "a['H'] <= anchors[i]['t'] and b['H'] >= anchors[i + 1]['t']",
            )
            out.append(
                record(
                    kind,
                    a,
                    b,
                    dict(
                        anchor=i,
                        anchor_depth=anchors[i]["d"],
                        next_anchor_depth=anchors[i + 1]["d"],
                        complete_gap_steps=anchors[i + 1]["t"] - anchors[i]["t"],
                    ),
                )
            )
            (HERE / "block_variation.json").write_text(json.dumps(out, indent=2) + "\n")
    cuts = J.cuts_for("seed63728127", [80, 160, 320])
    for a, b in zip(cuts, cuts[1:]):
        out.append(record("seed63728127", a, b, dict(actual_integer=a["M"])))
    (HERE / "block_variation.json").write_text(json.dumps(out, indent=2) + "\n")
