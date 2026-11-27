"""Grouped repair: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
import json

HERE = OUT
import prefix_blocks as P

V, G, J, ex, cs, DB = P.V, P.G, P.J, P.ex, P.cs, P.DB


def run():
    records = []
    for length in (128, 256):
        prefix = P.orbit_prefix(63728127, length)
        word, anchors, _, gap = P.setup_case(prefix, "ramp")
        old, _ = gap(1)
        Nmax = anchors[22]["J"] + 100
        schedule = J.B8.normal_schedule(cs.word_coefficients(word, Nmax + 1), Nmax)
        a, _ = G.guarded_chart(old)
        inveta = ex.operator(a["chartT"], [(1, 0), (0, 1)])[0] * a["denom"]
        for end in (9, 12, 16, 20):
            N = min((N for N in schedule if N >= anchors[end]["J"] + 2))
            new = DB.setup(word, N)
            b, _ = G.guarded_chart(new)
            bound = 8 * inveta / b["pair_gain"]
            C = ex.operator(a["chartT"], b["chartT"])[0] * F(a["denom"], b["denom"])
            _require(C <= bound, "C <= bound")
            meta = dict(
                prefix_length=length,
                end_anchor=end,
                log_inv_eta=J.lg(inveta),
                log_eight_bound=J.lg(bound),
                oldN=a["N"],
                newN=b["N"],
                log_C=J.lg(C),
            )
            print("paid selection", meta, flush=True)
            if bound < 1:
                extra = {
                    k: v for k, v in meta.items() if k not in ("oldN", "newN", "log_C")
                }
                row = V.record(f"actual{length}_ramp", old, new, extra)
                records.append(row)
                break
            records.append(meta)
        (HERE / "grouped_repair.json").write_text(json.dumps(records, indent=2) + "\n")
