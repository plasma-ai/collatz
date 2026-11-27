"""Paid parity-preserving unimodular charts and exact transport slack."""

# ruff: noqa: E402
from bootstrap import OUT, _require
import json

HERE = OUT
from fractions import Fraction as Q
import joint as J

ex, cs = J.exchange, J.cs


def egcd(a, b):
    oldr, r = (a, b)
    oldx, x = (1, 0)
    oldy, y = (0, 1)
    while r:
        q = oldr // r
        oldr, r = (r, oldr - q * r)
        oldx, x = (x, oldx - q * x)
        oldy, y = (y, oldy - q * y)
    if oldr < 0:
        oldr, oldx, oldy = (-oldr, -oldx, -oldy)
    _require(oldx * a + oldy * b == oldr, "oldx * a + oldy * b == oldr")
    return (oldr, oldx, oldy)


def exact_chart(S):
    w, z = S["coeffs"]
    det = cs.combine.det(w, z)
    _require(w[0] & 1 and z[0] & 1 and det, "w[0] & 1 and z[0] & 1 and det")
    gg, x, y = egcd(*w)
    _require(gg == 1, "gg == 1")
    v = (-y, x)
    _require(cs.combine.det(w, v) == 1, "cs.combine.det(w, v) == 1")
    if v[0] & 1:
        v = cs.add(v, w)
    t = Q(v[0] - Q(z[0], det), w[0])
    _require(
        tuple((Q(z[i], det) + t * w[i] for i in range(2))) == v,
        "tuple((Q(z[i], det) + t * w[i] for i in range(2))) == v",
    )
    j = (t / 2 + Q(1, 2)).__floor__()
    v = cs.add(v, w, -2 * j)
    t -= 2 * j
    _require(
        abs(t) <= 1 and (not v[0] & 1) and (cs.combine.det(w, v) == 1),
        "abs(t) <= 1 and (not v[0] & 1) and (cs.combine.det(w, v) == 1)",
    )
    raw1 = ex.norm(S["latticeT"], w)
    raw2 = ex.norm(S["latticeT"], z)
    rawv = ex.norm(S["latticeT"], v)
    bound = Q(raw2, abs(det)) + raw1
    _require(rawv <= bound <= 2 * raw2, "rawv <= bound <= 2 * raw2")
    out = dict(S)
    out.update(U=(w, v), chartT=ex.precompose(S["latticeT"], (w, v)))
    meta = dict(
        U=[[hex(t) for t in col] for col in (w, v)],
        selected_pair_det=det,
        second_over_pair=str(Q(rawv, raw2)),
        bound_over_pair=str(bound / raw2),
        first_is_actual_root=S["first_is_actual_root"],
    )
    return (out, meta)


def check_joint(old, new):
    dh = new["H"] - old["H"]
    Qn = 1 << old["H"]
    k = (new["rho"] - old["rho"]) // Qn
    R = [[1, 0], [-k, 1 << dh]]
    S = J.matmul(J.matmul(J.inv_unimodular(old["U"]), R), J.cols_to_mat(new["U"]))
    Srows = J.precompose_mat(old["chartT"], S)
    stretch = ex.operator(old["chartT"], Srows)[0]
    least = 1 / ex.operator(Srows, old["chartT"])[0]
    _require(
        Q(1 << dh, 2) <= stretch * least <= 2 * (1 << dh),
        "Q(1 << dh, 2) <= stretch * least <= 2 * (1 << dh)",
    )
    c = ex.operator(old["chartT"], new["chartT"])[0] * Q(old["denom"], new["denom"])
    phi_max = ex.operator(old["T"], new["T"])[0] * Q(old["scale"], new["scale"])
    phi_min = 1 / (ex.operator(new["T"], old["T"])[0] * Q(new["scale"], old["scale"]))
    _require(
        phi_min * stretch / (1 << dh) <= c <= phi_max * stretch / (1 << dh),
        "phi_min * stretch / (1 << dh) <= c <= phi_max * stretch / (1 << dh)",
    )
    slack = c * new["pair_gain"] / old["pair_gain"]
    _require(slack >= 1, "slack >= 1")
    invdelta = ex.operator(old["chartT"], [(1, 0), (0, 1)])[0] * old["denom"]
    sigma_new = 1 / new["pair_gain"]
    _require(c <= 2 * sigma_new * invdelta, "c <= 2 * sigma_new * invdelta")
    if old["M"] is not None and Qn > old["M"]:
        M = old["M"]
        _require(
            k == 0 and old["rho"] == new["rho"] == M,
            "k == 0 and old['rho'] == new['rho'] == M",
        )
        _require(
            old["pair_gain"] / J.norms.gamma(new, M)[0] <= c,
            "old['pair_gain'] / J.norms.gamma(new, M)[0] <= c",
        )
    return dict(
        oldN=old["N"],
        newN=new["N"],
        C=[hex(c.numerator), hex(c.denominator)],
        log_C=J.lg(c),
        slack=[hex(slack.numerator), hex(slack.denominator)],
        log_slack=J.lg(slack),
        root_refinement=k == 0,
        stretch_det_ratio=str(stretch * least / (1 << dh)),
    )


def abstract_counterexamples():
    rows = []
    for e in (2, 4, 8, 16):
        L = 1 << e
        charts = [[(Q(1), Q(0)), (Q(0), b)] for b in (Q(L), Q(1, L), Q(L))]
        C = [ex.operator(charts[i], charts[i + 1])[0] for i in (0, 1)]
        _require(C == [1, L * L], "C == [1, L * L]")
        rows.append(
            dict(
                L=L,
                C=[str(c) for c in C],
                pi_sum=2 * e,
                cusp_change=0,
                cusp_ratio=[L, L, L],
            )
        )
    return rows


def run():
    rows = []
    for kind, Ns in [
        ("tm", [100, 200, 400]),
        ("burst", [88, 120, 200]),
        ("seed63728127", [80, 160, 320]),
    ]:
        cuts = J.cuts_for(kind, Ns)
        paid = []
        meta = []
        for S in cuts:
            P, m = exact_chart(S)
            paid.append(P)
            meta.append(m)
        comparisons = []
        product = Q(1)
        slack_product = Q(1)
        for i, (old, new) in enumerate(zip(paid, paid[1:])):
            r = check_joint(old, new)
            old_C = ex.operator(cuts[i]["chartT"], cuts[i + 1]["chartT"])[0] * Q(
                cuts[i]["denom"], cuts[i + 1]["denom"]
            )
            r["old_log_C"] = J.lg(old_C)
            product *= Q(int(r["C"][0], 16), int(r["C"][1], 16))
            slack_product *= Q(int(r["slack"][0], 16), int(r["slack"][1], 16))
            comparisons.append(r)
            print(
                kind,
                {
                    k: r[k]
                    for k in (
                        "oldN",
                        "newN",
                        "log_C",
                        "old_log_C",
                        "log_slack",
                        "root_refinement",
                    )
                },
                flush=True,
            )
        _require(
            product == paid[0]["pair_gain"] / paid[-1]["pair_gain"] * slack_product,
            "product == paid[0]['pair_gain'] / paid[-1]['pair_gain'] * slack_product",
        )
        rows.append(
            dict(
                kind=kind,
                charts=meta,
                comparisons=comparisons,
                product=[hex(product.numerator), hex(product.denominator)],
            )
        )
    (HERE / "basis_transport.json").write_text(
        json.dumps(dict(carry=rows, abstract=abstract_counterexamples()), indent=2)
        + "\n"
    )
