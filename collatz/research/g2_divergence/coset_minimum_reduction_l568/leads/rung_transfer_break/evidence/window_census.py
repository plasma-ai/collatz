#!/usr/bin/env python3
"""RESOLVE 4.5 deepening: FULL-WINDOW membership census. For pairs 5..9 and
both signs, every reduced carry r_t = [unit * 2^t]_{D_p}, t in [0, 200000),
is looked up in the previous rung's pinned-window value dictionary (both prev
signs). Reports hits, the set of distinct anchor shifts (tau - t) mod ord
among hits (expect exactly one when the shift law holds), and first/last hit.
Stdlib only, exact integers.
"""

import json
import sys

RUNGS = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
W = 200000

ORD_PREV = {   # exact orders of 2 mod D_prev, verified in rz_verify.py (V5)
    7153: 1705,
    5077565: 1001140,
    1738366812781: 36215055468,
    420491770248316829: 3433941554912820,
    40432553845953101497907: 1146192361748037144810,
}


def spine():
    out = []
    for i, (A, K) in enumerate(RUNGS, start=1):
        e = 2**A - 3**K
        out.append({"index": i, "A": A, "K": K, "e": e, "D": abs(e),
                    "eps": 1 if e > 0 else -1})
    return out


def main():
    S = spine()
    report = []
    for i in range(5, 10):
        pp, p, c = S[i - 3], S[i - 2], S[i - 1]
        D_pp, D_p, D = pp["D"], p["D"], c["D"]
        a, cc = c["A"] - p["A"], c["K"] - p["K"]
        e_prime = 2**a - 3**cc
        eps = c["eps"]
        o_p = ORD_PREV[D_p]
        # previous window dictionaries
        prev = {}
        for sig_prev in (1, -1):
            y = (sig_prev * pow(D_pp, -1, D_p)) % D_p
            d = {}
            for t in range(W):
                if y not in d:
                    d[y] = t
                y += y
                if y >= D_p:
                    y -= D_p
            prev[sig_prev] = d
        pair_label = f"{p['A'],p['K']}->{c['A'],c['K']}"
        for sigma in (1, -1):
            inv3K = pow(pow(3, p["K"], D_p), -1, D_p)
            invE = pow(e_prime % D_p, -1, D_p)
            unit = ((-eps * sigma) * inv3K * invE) % D_p
            r = unit
            hits = {1: 0, -1: 0}
            deltas = {1: set(), -1: set()}
            first_hit = {1: None, -1: None}
            last_hit = {1: None, -1: None}
            for t in range(W):
                for sig_prev in (1, -1):
                    tau = prev[sig_prev].get(r)
                    if tau is not None:
                        hits[sig_prev] += 1
                        deltas[sig_prev].add((tau - t) % o_p)
                        if first_hit[sig_prev] is None:
                            first_hit[sig_prev] = t
                        last_hit[sig_prev] = t
                r += r
                if r >= D_p:
                    r -= D_p
            row = {"pair": pair_label, "sigma": sigma, "ord_prev": str(o_p)}
            for sig_prev in (1, -1):
                ds = sorted(deltas[sig_prev])
                row[f"prev{sig_prev:+d}"] = {
                    "hits": hits[sig_prev],
                    "distinct_deltas_mod_ord": [str(d) for d in ds[:5]],
                    "n_distinct_deltas": len(ds),
                    "first_hit_t": first_hit[sig_prev],
                    "last_hit_t": last_hit[sig_prev]}
                print(f"{pair_label} sigma={sigma:+d} prev_sign={sig_prev:+d}: "
                      f"hits={hits[sig_prev]}/200000 "
                      f"deltas(mod ord)={[str(d) for d in ds[:3]]} "
                      f"(n={len(ds)}) first={first_hit[sig_prev]} "
                      f"last={last_hit[sig_prev]}")
            report.append(row)
    with open(sys.argv[1], "w") as f:
        json.dump(report, f, indent=1)
    print("RZ_WINDOW_MEMBERSHIP DONE")


if __name__ == "__main__":
    main()
