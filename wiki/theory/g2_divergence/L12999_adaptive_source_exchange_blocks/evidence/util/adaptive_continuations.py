"""Two further dynamic-basis edges after the supported remainder-37 prefix.

All first/second cuts 110..148, a terminal at second+1, complete prices and
causal actual-difference support. Reconstruct, do not read cached success.
The purpose is to test the changed mechanism, not to claim AF from a census.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
ns = runpy.run_path(str(HERE / "repair_tests.py"))
sb, cuts, hs = ns["sb"], ns["cuts"], ns["hs"]
edge, core, unsupported, need = ns["edge"], ns["core"], ns["unsupported"], ns["need"]
case = next(c for c in ns["cases"] if c["name"] == "remainder_37")
q = F(case["tiny"])
old = {F(e["q_in"]) for e in case["prefix"]} | {q}
Xmin = min(cuts[t].X for t in range(110,149))
Hmax = max(2 * cuts[t].cap**2 * cuts[t].X for t in range(110,149))
cap = isqrt((Hmax+2*Xmin-1)//(2*Xmin)) + 1
need(2*cap**2*Xmin >= Hmax, "complete all-cut union height")
triples = sb.triples(Xmin, cap)
idx = sb.index(triples)
print("all-cut bank", len(triples), flush=True)
rows = []
for consuming in (True, False):
    kinds = ("exchange",) if consuming else ("exchange", "plant")
    first = {}
    raw_first = 0
    for t in range(110,148):
        if not cuts[t].body(q):
            continue
        for out in sb.outgoing(cuts[t], q, idx, kinds):
            r = out["q"]
            if not cuts[t+1].body(r):
                # A later eligible terminal can still exist; do not discard
                # it without scanning the declared future cuts below.
                possible = [v for v in range(t+1,149) if cuts[v].body(r)]
                if not possible:
                    continue
                v0 = possible[0]
            else:
                v0 = t+1
            e = edge(q, r, t, v0)
            need(e["paid"], "first edge complete")
            if not e["output_support"] or not e["adaptive_coefficient_support"]:
                continue
            raw_first += 1
            first.setdefault(r, e)
    seconds = []
    fresh = []
    fresh_consuming_second = []
    reset = []
    for r, e in first.items():
        for u in range(e["t"]+1,149):
            if not cuts[u].body(r):
                continue
            for out in sb.outgoing(cuts[u], r, idx, kinds):
                w = out["q"]
                if not cuts[u+1].body(w):
                    continue
                f = edge(r, w, u, u+1)
                need(f["paid"], "second edge complete")
                if not f["output_support"] or not f["adaptive_coefficient_support"]:
                    continue
                first_at_u = edge(q, r, e["t"], u)
                need(first_at_u["paid"], "first edge pays at actual second cut")
                result = dict(first=first_at_u, second=f)
                seconds.append(result)
                if r not in old and w not in old and w != r:
                    fresh.append(result)
                    if core((w/r).denominator) > 1:
                        fresh_consuming_second.append(result)
                if any(v < 0 for v in f["native_changes"]):
                    reset.append(result)
    summary = dict(consuming=consuming, raw_first_occurrences=raw_first,
                   distinct_first_outputs=len(first), complete_two_edges=len(seconds),
                   globally_fresh_original_continuations=len(fresh),
                   fresh_with_consuming_second=len(fresh_consuming_second),
                   second_edge_native_resets=len(reset))
    print(summary, flush=True)
    rows.append(dict(summary=summary, first=list(first.values()),
                     sample_fresh=fresh[:3], sample_reset=reset[:3],
                     sample_fresh_consuming_second=fresh_consuming_second[:3],
                     sample_continuations=seconds[:3]))
(OUT / "adaptive_continuations.json").write_text(json.dumps(rows,indent=2)+"\n")
print("adaptive continuation first test complete", flush=True)
