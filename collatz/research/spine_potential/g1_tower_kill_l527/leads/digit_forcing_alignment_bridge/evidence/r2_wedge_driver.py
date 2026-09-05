#!/usr/bin/env python3
"""RESOLVE 1.20 — THEOREM R2 driver: the anchor-dominant endpoint family.

Exact stdlib integer arithmetic only. Every bound is checked as an integer
inequality; no floats decide any verdict. All search/iteration bounds are
fixed constants below (nothing open-ended). Output-report path is argv[1].

Word under test (the endpoint family, c = 5/8):
  prefix 1^(A-1) 0, then block i = 1^(L_i) 0 with t_1 = A,
  L_i = ceil(5 t_i / 8), t_(i+1) = t_i + L_i + 1.
Controls: the same construction at c = 1/2 (sub-critical), and the +1
deletion at the sign-site. Plus the w_R deficit trend (schedule-only) and
the corridor-cell wedge algebra (exact fractions).
"""

import json
import sys
from fractions import Fraction

# ---- fixed bounds (bounded up front; nothing open-ended) ----
A = 64                # prefix parameter of the endpoint family
BLOCKS_BUILD = 13     # blocks built for the c=5/8 word
BLOCKS_AUDIT = 12     # blocks audited positionwise (last built block = horizon)
BLOCKS_SUB = 12       # blocks for the sub-critical c=1/2 control
WR_BLOCKS = 44        # w_R schedule blocks for the deficit trend
V_LIST = [10, 100, 1000]  # strong-H1 thresholds measured

CHECKS = []


def check(name, ok, detail):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name, json.dumps(detail)[:220])
    return ok


def floor_log2_pow3(o):
    """floor(o*log2(3)) exactly, via bit_length of 3**o."""
    return (3 ** o).bit_length() - 1


def build_endpoint_word(A, blocks, num, den):
    """Anchor-dominant word: prefix 1^(A-1) 0, blocks 1^(L_i) 0, L_i=ceil(num*t_i/den)."""
    w = [1] * (A - 1) + [0]
    t = A
    sched = []
    for _ in range(blocks):
        L = -((-num * t) // den)          # ceil(num*t/den)
        w += [1] * L + [0]
        sched.append({"t": t, "L": L, "N": t + L})
        t = t + L + 1
    return w, sched


def T_step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def carries(w, upto):
    """O_n, C_n for n = 0..upto (lists)."""
    O = [0] * (upto + 1)
    C = [0] * (upto + 1)
    for n in range(upto):
        O[n + 1] = O[n] + w[n]
        C[n + 1] = 3 ** w[n] * C[n] + w[n] * (1 << n)
    return O, C


def least_realizer(O_N, C_N, N):
    """R_N = (-C_N * 3^(-O_N)) mod 2^N."""
    m = 1 << N
    return (-C_N * pow(pow(3, O_N, m), -1, m)) % m


def forward_parity_audit(m, w, N):
    """Run T forward from m for N steps; compare parity word to w[0:N]."""
    x = m
    for k in range(N):
        if (x & 1) != w[k]:
            return False, k
        x = T_step(x)
    return True, N


def v2(x):
    return (x & -x).bit_length() - 1 if x else -1


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "r2_wedge_report.json"
    report = {"iteration": "1.20", "driver": "r2_wedge_driver"}

    # ---- integer certificates the theorem's constants use ----
    check("cert:3^8<2^13 (log2 3 < 13/8, so 5/8 is super-critical)",
          3 ** 8 < 2 ** 13, {"lhs": 3 ** 8, "rhs": 2 ** 13})
    check("cert:3^104<2^165 (13/8 - log2 3 > 1/26)",
          3 ** 104 < 2 ** 165,
          {"bitlen_3^104": (3 ** 104).bit_length(), "rhs_exp": 165})
    check("cert:3^2>2^3 (log2 3 > 3/2, so 1/2 is sub-critical)",
          3 ** 2 > 2 ** 3, {"lhs": 9, "rhs": 8})

    # ---- the endpoint word, c = 5/8 ----
    w, sched = build_endpoint_word(A, BLOCKS_BUILD, 5, 8)
    Nw = len(w)
    report["endpoint_word_length"] = Nw
    report["schedule"] = sched[:BLOCKS_AUDIT]

    # anchor scores strictly descend (claim (c)(ii))
    scores = [3 * s["L"] - 2 * s["t"] for s in sched]
    check("R2c:anchor_scores_strictly_descend",
          all(scores[i + 1] < scores[i] for i in range(len(scores) - 1)),
          {"scores_first6": scores[:6]})

    # pd inventory positionwise by suffix maxima (nothing trusted from construction)
    d = [0] * Nw
    run = 0
    for k in range(Nw - 1, -1, -1):
        run = run + 1 if w[k] == 1 else 0
        d[k] = run if w[k] == 1 else 0
    a = [3 * d[k] - 2 * k for k in range(Nw)]
    horizon = sched[BLOCKS_AUDIT - 1]["N"] + 1  # audit through end of block BLOCKS_AUDIT
    # suffix maxima over the FULL built word (block BLOCKS_BUILD is the lookahead)
    sufmax = [0] * Nw
    m = a[Nw - 1]
    for k in range(Nw - 1, -1, -1):
        m = max(m, a[k])
        sufmax[k] = m
    pd = [k for k in range(horizon) if a[k] >= sufmax[k]]
    anchors = {s["t"] for s in sched[:BLOCKS_AUDIT]}
    # claimed inventory: prefix-run early positions, anchor starts, early anchor tails
    claimed = set()
    a_next = {}
    for i, s in enumerate(sched[:BLOCKS_AUDIT]):
        nxt = scores[i + 1]  # next anchor's score (block BLOCKS_AUDIT+1 exists in build)
        a_next[s["t"]] = nxt
        for j in range(s["L"]):
            if a[s["t"]] - 5 * j >= nxt:
                claimed.add(s["t"] + j)
    for j in range(A - 1):
        if a[j] >= scores[0]:
            claimed.add(j)
    check("R2c:pd_inventory_positionwise_matches_claim",
          set(pd) == claimed,
          {"pd_count": len(pd), "sym_diff": len(set(pd) ^ claimed)})
    check("R2c:every_anchor_is_pd", anchors <= set(pd), {"anchors": len(anchors)})
    # zeros never pd; H1 depth floor 39*t/64 - 2 on every pd in block i
    zeros_pd = [k for k in pd if w[k] == 0]
    check("R2c:no_zero_is_pd", not zeros_pd, {"zeros_pd": zeros_pd[:5]})
    floor_ok = True
    per_block_min = []
    for i, s in enumerate(sched[:BLOCKS_AUDIT]):
        lo = s["t"]
        hi = sched[i + 1]["t"] if i + 1 < BLOCKS_AUDIT else horizon
        blockpd = [k for k in pd if lo <= k < hi]
        mind = min(d[k] for k in blockpd)
        per_block_min.append(mind)
        if 64 * mind < 39 * s["t"] - 128:  # d >= 39 t/64 - 2 as integers
            floor_ok = False
    check("R2c:H1_depth_floor_39t/64-2_on_every_audited_block",
          floor_ok, {"per_block_min_pd_depth": per_block_min})
    check("R2c:pd_depths_strictly_increase_blockwise",
          all(per_block_min[i + 1] > per_block_min[i]
              for i in range(len(per_block_min) - 1)),
          {"mins": per_block_min})
    # measured strong-H1 threshold K(V) is linear (K(V) <= 5V + 2A measured)
    kv = {}
    for V in V_LIST:
        bad = [k for k in pd if d[k] <= V]
        K = (max(bad) + 1) if bad else 0
        kv[V] = K
    check("R2c:strong_H1_threshold_linear_K(V)<=5V+2A",
          all(kv[V] <= 5 * V + 2 * A for V in V_LIST), {"K(V)": kv})

    # DIV*: 3^(O_N) / 2^N grows — margin floor(O_N log2 3) - N increases to +inf
    O, C = carries(w, horizon)
    div_margins = [floor_log2_pow3(O[s["N"]]) - s["N"] for s in sched[:BLOCKS_AUDIT]]
    check("R2d:DIVstar_margin_increases",
          all(y > x for x, y in zip(div_margins, div_margins[1:]))
          and div_margins[-1] > div_margins[0] > 0,
          {"margins": div_margins})

    # THEOREM E re-anchor law: from every zero, next anchor at distance 1, depth L>2/3
    zero_positions = [k for k in range(horizon) if w[k] == 0]
    e_ok = all(w[k + 1] == 1 and d[k + 1] * 3 > 2 for k in zero_positions
               if k + 1 < horizon)
    check("R2e:theoremE_reanchor_within_3/2_trivially",
          e_ok, {"zeros_checked": len(zero_positions)})

    # ---- THE FORCING (R2 core) per audited block ----
    rows = []
    forcing_ok = True
    signsite_reject = 0
    prevR = -1
    monotone = True
    for i, s in enumerate(sched[:BLOCKS_AUDIT]):
        t_i, L_i, N_i = s["t"], s["L"], s["N"]
        R = least_realizer(O[N_i], C[N_i], N_i)
        ok, upto = forward_parity_audit(R, w, N_i)
        if not ok:
            forcing_ok = False
            rows.append({"block": i + 1, "audit_failed_at": upto})
            continue
        if R <= prevR:
            monotone = False
        prevR = R
        # walk to the anchor and check the run law + sign-site
        x = R
        for _ in range(t_i):
            x = T_step(x)
        run_law = v2(x + 1) >= L_i
        signsite = v2(x) < L_i  # +1 deleted: must FAIL (x odd at a run start)
        if run_law and signsite:
            signsite_reject += 1
        # proved bounds, exact integer forms
        env = (R + 1) * 3 ** O[t_i] >= 1 << (L_i + O[t_i])          # envelope form
        n1a = (R + 1) * 3 ** O[t_i] >= (1 << (t_i + L_i)) - (1 << t_i) - C[t_i]  # N1(a)+1
        beta = R.bit_length() - 1
        bound_env = L_i + O[t_i] - floor_log2_pow3(O[t_i]) - 1       # env exponent floor
        rate = 43 * beta >= N_i - 44                                  # beta >= (N-1)/43 - 1
        deltahat = floor_log2_pow3(O[t_i]) - t_i - L_i
        lam = 3 ** O[t_i] + C[t_i]
        delta = lam.bit_length() - 1 - t_i - L_i
        n1b = (delta > -5) or (beta >= -delta - 3)                    # N1(b) when it applies
        supercrit = 26 * deltahat <= -t_i + 52                        # deltahat <= -(t_i-52)/26
        if not (run_law and env and n1a and rate and n1b and supercrit):
            forcing_ok = False
        rows.append({"block": i + 1, "t": t_i, "L": L_i, "N": N_i,
                     "beta": beta, "env_bound_exp": bound_env,
                     "deltahat": deltahat, "delta": delta,
                     "run_law": run_law, "env": env, "n1a": n1a,
                     "rate43": rate, "n1b": n1b})
    report["endpoint_blocks"] = rows
    check("R2a:forcing_bounds_hold_on_all_audited_blocks", forcing_ok,
          {"blocks": len(rows),
           "beta_seq": [r.get("beta") for r in rows],
           "bound_seq": [r.get("env_bound_exp") for r in rows],
           "deltahat_seq": [r.get("deltahat") for r in rows]})
    check("R2b:least_realizers_strictly_increase", monotone, {})
    check("R2:signsite_+1_deletion_rejected_at_every_anchor",
          signsite_reject == len(rows), {"rejected": signsite_reject})

    # ---- sub-critical control, c = 1/2 (N1(c) side of the partition) ----
    w2, sched2 = build_endpoint_word(A, BLOCKS_SUB, 1, 2)
    O2, C2 = carries(w2, sched2[BLOCKS_SUB - 1]["N"] + 1)
    sub_rows = []
    sub_vacuous = True
    for i, s in enumerate(sched2[:BLOCKS_SUB]):
        t_i, L_i, N_i = s["t"], s["L"], s["N"]
        exp = L_i + O2[t_i] - floor_log2_pow3(O2[t_i]) - 1
        deltahat = floor_log2_pow3(O2[t_i]) - t_i - L_i
        R = least_realizer(O2[N_i], C2[N_i], N_i)
        beta = R.bit_length() - 1
        if i >= 2 and exp > 0:
            sub_vacuous = False
        sub_rows.append({"block": i + 1, "t": t_i, "L": L_i,
                         "env_bound_exp": exp, "deltahat": deltahat, "beta": beta})
    report["subcritical_blocks"] = sub_rows
    check("R2ctl:subcritical_c=1/2_bound_vacuous_from_block_3_on",
          sub_vacuous,
          {"exps": [r["env_bound_exp"] for r in sub_rows],
           "deltahats": [r["deltahat"] for r in sub_rows],
           "betas_measured_only": [r["beta"] for r in sub_rows]})

    # ---- w_R deficit trend (schedule-only; CONVERGE's open-remainder item) ----
    dR, gR = [8], []
    for _ in range(WR_BLOCKS - 1):
        gR.append(-((-3 * dR[-1]) // 10))
        dR.append(-((-6 * dR[-1]) // 5))
    tpos, ones = 0, 0
    wr_rows = []
    ratios = []
    for i in range(WR_BLOCKS):
        deltahat = floor_log2_pow3(ones) - tpos - dR[i]
        wr_rows.append({"i": i + 1, "d": dR[i], "t": tpos, "deltahat": deltahat})
        ratios.append(Fraction(deltahat, dR[i]))
        ones += dR[i]
        tpos += dR[i] + (gR[i] if i < len(gR) else 0)
    report["wR_deficit_trend"] = wr_rows[:12] + wr_rows[-4:]
    early_forced = all(r["deltahat"] <= 0 for r in wr_rows[:9])
    late_immune = all(r["deltahat"] > 0 for r in wr_rows[9:])
    increasing = all(wr_rows[i + 1]["deltahat"] > wr_rows[i]["deltahat"]
                     for i in range(9, WR_BLOCKS - 1))
    tail_ratio_ok = ratios[-1] > Fraction(2, 5)   # analytic limit 5*log2(3) - 15/2
    check("wR:deltahat<=0_thru_block9_then_positive_increasing_(immune_from_10)",
          early_forced and late_immune and increasing and tail_ratio_ok,
          {"sign_change_block": 10, "ratio_last": float(ratios[-1]),
           "analytic_limit": "5*log2(3)-15/2 ~ 0.42482",
           "last_rows": wr_rows[-3:]})

    # ---- the corridor-cell wedge algebra (exact fractions) ----
    log23_lo, log23_hi = Fraction(84, 53), Fraction(165, 104)  # 3^53>2^84, 3^104<2^165
    check("cert:3^53>2^84 and 3^104<2^165 bracket log2 3",
          3 ** 53 > 2 ** 84 and 3 ** 104 < 2 ** 165, {})
    cells = []
    for name, Rr, Bb in [("corridor_point", Fraction(17, 10), Fraction(1, 10)),
                         ("endpoint_family", Fraction(13, 8), Fraction(0)),
                         ("wstar", Fraction(0), Fraction(0))]:
        if name == "wstar":
            # slope form: L/t -> 1/4 sub-critical: 1/4 < log2(3)-1
            killed = Fraction(1, 4) > log23_hi - 1
            cells.append({"cell": name, "killed_by_archimedean": bool(killed),
                          "note": "slope 1/4 sub-critical (immune)"})
            continue
        killed = Rr + Bb > log23_hi          # R+beta > log2 3 (safe direction)
        pd_ok = 3 * Rr - 5 - 2 * Bb < 0      # genuinely H1 (descending scores)
        divs = 1 + Bb < log23_lo             # density 1/(1+beta) > log3 2
        cells.append({"cell": name, "R": str(Rr), "beta": str(Bb),
                      "killed_by_archimedean": bool(killed),
                      "pd_descent_H1": bool(pd_ok), "DIVstar": bool(divs)})
    report["wedge_cells"] = cells
    check("wedge:corridor_and_endpoint_killed+H1+DIVstar;wstar_immune",
          cells[0]["killed_by_archimedean"] and cells[0]["pd_descent_H1"]
          and cells[0]["DIVstar"] and cells[1]["killed_by_archimedean"]
          and cells[1]["pd_descent_H1"] and cells[1]["DIVstar"]
          and not cells[2]["killed_by_archimedean"], {"cells": cells})

    # ---- aperiodicity: run lengths strictly increase ----
    check("R2f:anchor_runs_strictly_increase_(aperiodic)",
          all(sched[i + 1]["L"] > sched[i]["L"] for i in range(BLOCKS_AUDIT - 1)),
          {"L_first6": [s["L"] for s in sched[:6]]})

    fails = [c["name"] for c in CHECKS if not c["ok"]]
    report["checks"] = CHECKS
    report["failures"] = fails
    with open(out, "w") as f:
        json.dump(report, f, indent=1)
    print(f"CHECKS={len(CHECKS)} FAILURES={len(fails)}")
    print(("PASS" if not fails else "FAIL") + f" r2_wedge_driver -> {out}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
