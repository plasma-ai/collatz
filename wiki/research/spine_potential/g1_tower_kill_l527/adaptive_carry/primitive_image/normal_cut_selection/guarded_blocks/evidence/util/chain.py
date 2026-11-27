"""Chain: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
import json

HERE = OUT
import prefix_blocks as P

G, J, ex, cs, DB = P.G, P.J, P.ex, P.cs, P.DB


def pack(x):
    return [hex(x.numerator), hex(x.denominator)]


def run():
    prefix = P.orbit_prefix(63728127, 256)
    word, anchors, _, gap = P.setup_case(prefix, "ramp")
    initial, _ = gap(1)
    Nmax = anchors[37]["J"] + 80
    schedule = J.B8.normal_schedule(cs.word_coefficients(word, Nmax + 1), Nmax)
    cuts = [G.guarded_chart(initial)[0]]
    edges = []
    trials = []
    for candidates in ((20,), (28, 36)):
        old = cuts[-1]
        inveta = ex.operator(old["chartT"], [(1, 0), (0, 1)])[0] * old["denom"]
        found = False
        for end in candidates:
            N = min((N for N in schedule if N >= anchors[end]["J"] + 2))
            new = G.guarded_chart(DB.setup(word, N))[0]
            paid = 8 * inveta / new["pair_gain"]
            trials.append(dict(end_anchor=end, N=N, log_paid=J.lg(paid)))
            print("chain candidate", trials[-1], flush=True)
            if paid >= 1:
                continue
            C = ex.operator(old["chartT"], new["chartT"])[0] * F(
                old["denom"], new["denom"]
            )
            _require(C <= paid, "C <= paid")
            dh = new["H"] - old["H"]
            k = (new["rho"] - old["rho"]) // (1 << old["H"])
            Sm = J.matmul(
                J.matmul(J.inv_unimodular(old["U"]), [[1, 0], [-k, 1 << dh]]),
                J.cols_to_mat(new["U"]),
            )
            _require(
                Sm[0][0] & 1 and Sm[0][1] % 6 == 0, "Sm[0][0] & 1 and Sm[0][1] % 6 == 0"
            )
            edges.append(
                dict(
                    oldN=old["N"],
                    newN=N,
                    log_C=J.lg(C),
                    log_paid=J.lg(paid),
                    exact_C=pack(C),
                    paid_bound=pack(paid),
                    transport_hex=[[hex(x) for x in row] for row in Sm],
                )
            )
            cuts.append(new)
            found = True
            break
        if not found:
            break
    witnesses = []
    product = F(1)
    paid_product = F(1)
    for e in edges:
        product *= F(*[int(x, 16) for x in e["exact_C"]])
        paid_product *= F(*[int(x, 16) for x in e["paid_bound"]])
    for S in cuts:
        w = cs.add(cs.scale(S["U"][0], 3), S["U"][1], 1)
        z = (w[0], (1 << S["H"]) * w[1] - S["rho"] * w[0])
        rec = G.lift_record(S, z, G.image_data(S))
        rec.update(N=S["N"], chart_coordinate=[3, 1])
        _require(
            rec["guard"] and rec["odd_slope"] and (not rec["actual_root"]),
            "rec['guard'] and rec['odd_slope'] and (not rec['actual_root'])",
        )
        witnesses.append(rec)
    costs = [
        F(*[int(x, 16) for x in r["h1_hex"]]) / (1 << r["horizon"]) for r in witnesses
    ]
    _require(
        costs[-1] <= product * costs[0] <= paid_product * costs[0],
        "costs[-1] <= product * costs[0] <= paid_product * costs[0]",
    )
    out = dict(
        prefix="".join(map(str, prefix)),
        tail="successive 1^(16+i)0, i>=0",
        edges=edges,
        candidate_tests=trials,
        witnesses=witnesses,
        exact_product=pack(product),
        paid_product=pack(paid_product),
        log_exact_product=J.lg(product),
        log_paid_product=J.lg(paid_product),
        log_actual_fixed_direction_ratio=J.lg(costs[-1] / costs[0]),
        scope="finite chain on one formal H1 word; no cofinal product or integer realization asserted",
    )
    (HERE / "chain.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        "chain complete",
        [(e["oldN"], e["newN"]) for e in edges],
        "paid product log",
        J.lg(paid_product),
        flush=True,
    )
