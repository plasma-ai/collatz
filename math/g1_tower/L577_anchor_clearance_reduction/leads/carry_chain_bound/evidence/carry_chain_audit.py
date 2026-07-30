#!/usr/bin/env python3
"""Independent audit of the carry-chain bound (the repaired display).

Independent implementation (shares no code with attack_probe.py,
indep_sust.py, or clearance_ceiling.py). For every seed's orbit run to 1
(+64-step buffer so every future max is attained inside the window):

  1. compute anchors, depths, exits, and Q_r = D3(x_{e(r)}) DIRECTLY from
     the attained-max definition;
  2. cross-validate L577(C): Q_r = max(0, 3d'-2g, Q_{r'} - 2(d'+g)) for
     every consecutive anchor pair (my bookkeeping must reproduce it);
  3. find maximal chains of consecutive CARRIED transitions
     (Q_r == Q_{r'} - 2(d'+g)) and, per chain, exact-integer-test:
       [A] repaired display: 2^(Q0+5*dO+8*dEv) <= 3^(3(dO+dEv)) * (x0+1)^3
       [B] draft's display:  2^(Q0+2*dEv) * 3^(3*dO) <= 2^(3*dO) * (x0+1)^3
       [C] draft's final:    2^(2M+Q0) <= (x0+1)^3
       [D] repaired final:   2^(8M+Q0) <= 3^(3M) * (x0+1)^3
     where x0 = x at the chain's starting exit, dO = odd steps, dEv = even
     steps across the chain (exit-to-exit), M = carried transitions;
  4. controls that MUST fail: reset-only recursion (fails on every
     strictly-carried transition); CP2 with constant 2 (Q_r <= 2*log2(x+1),
     i.e. 2^Q_r <= (x+1)^2).

Everything is exact integer arithmetic; no floats in any verdict.
"""

import json
import sys
from fractions import Fraction


def orbit_to_one(n: int, cap: int = 10_000_000):
    """Shortcut-T orbit until first hit of 1, then 64 buffer steps."""
    xs = [n]
    x = n
    steps = 0
    while x != 1:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
        steps += 1
        if steps > cap:
            raise RuntimeError(f"cap exceeded at seed {n}")
    for _ in range(64):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
    return xs


def v2(m: int) -> int:
    return (m & -m).bit_length() - 1


def analyse(n: int):
    xs = orbit_to_one(n)
    t1 = xs.index(1)
    W = len(xs)
    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(W)]
    # suffix max of B, attained inside the window for k <= t1+60
    suf = [0] * W
    m = B[-1]
    for k in range(W - 1, -1, -1):
        m = max(m, B[k])
        suf[k] = m
    # anchors: a_r >= 1 and (r == 0 or a_{r-1} == 0); usable if exit well
    # inside the window
    anchors = [r for r in range(W)
               if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
    anchors = [r for r in anchors if r + a[r] <= t1 + 8]
    rows = []
    for r in anchors:
        d = a[r]
        e = r + d
        Q = max(0, suf[e] + 2 * e)  # D3(x_e) = max_{j>=e} B_j + 2e; >= 0 always
        rows.append({"r": r, "d": d, "e": e, "Q": Q, "xe": xs[e]})
    return xs, rows


def main() -> int:
    seed_max = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000
    recursion_checks = 0
    recursion_fails = 0
    control_reset_only_fires = 0
    control_cp2_const2_fires = 0
    cp2_checks = 0
    cp2_fails = 0
    chains_tested = 0
    viol = {"A": 0, "B": 0, "C": 0, "D": 0}
    max_M = 0
    max_dprime_in_chain = 0
    # closest approach of the draft display [B]: minimise
    # log2(RHS) - log2(LHS) proxy via Fraction ratio; store top rows
    closest_B = None  # (ratio_num, ratio_den, seed, M, dO, dEv, Q0)
    witness_max_M = None

    for n in range(3, seed_max + 1, 2):
        xs, rows = analyse(n)
        # CP2 at s=1 in exact form + constant-2 control, at every anchor exit
        for row in rows:
            cp2_checks += 1
            if (1 << row["Q"]) > (row["xe"] + 1) ** 3:
                cp2_fails += 1
            if (1 << row["Q"]) > (row["xe"] + 1) ** 2:
                control_cp2_const2_fires += 1
        # consecutive-anchor transitions: recursion check + carried flags
        carried = []
        for i in range(len(rows) - 1):
            r, rp = rows[i], rows[i + 1]
            dpr = rp["d"]
            g = rp["r"] - r["e"]
            assert g >= 1
            recursion_checks += 1
            rhs = max(0, 3 * dpr - 2 * g, rp["Q"] - 2 * (dpr + g))
            if r["Q"] != rhs:
                recursion_fails += 1
            if r["Q"] != max(0, 3 * dpr - 2 * g):
                control_reset_only_fires += 1
            carried.append(r["Q"] == rp["Q"] - 2 * (dpr + g))
        # maximal carried chains
        i = 0
        while i < len(carried):
            if not carried[i]:
                i += 1
                continue
            j = i
            while j < len(carried) and carried[j]:
                j += 1
            # chain: transitions i..j-1, anchors rows[i..j]
            M = j - i
            r0 = rows[i]
            x0 = r0["xe"]
            Q0 = r0["Q"]
            dO = sum(rows[t]["d"] for t in range(i + 1, j + 1))
            dEv = sum(rows[t]["r"] - rows[t - 1]["e"]
                      for t in range(i + 1, j + 1))
            chains_tested += 1
            if M > max_M:
                max_M = M
                witness_max_M = {"seed": n, "M": M, "Q0": Q0, "x0": x0,
                                 "dO": dO, "dEv": dEv}
            max_dprime_in_chain = max(
                max_dprime_in_chain,
                max(rows[t]["d"] for t in range(i + 1, j + 1)))
            cube = (x0 + 1) ** 3
            # [A] repaired display
            if (1 << (Q0 + 5 * dO + 8 * dEv)) > 3 ** (3 * (dO + dEv)) * cube:
                viol["A"] += 1
            # [B] draft display
            lhsB = (1 << (Q0 + 2 * dEv)) * 3 ** (3 * dO)
            rhsB = (1 << (3 * dO)) * cube
            if lhsB > rhsB:
                viol["B"] += 1
            ratio = Fraction(rhsB, lhsB)
            if closest_B is None or ratio < closest_B[0]:
                closest_B = (ratio, n, M, dO, dEv, Q0)
            # [C] draft final
            if (1 << (2 * M + Q0)) > cube:
                viol["C"] += 1
            # [D] repaired final
            if (1 << (8 * M + Q0)) > 3 ** (3 * M) * cube:
                viol["D"] += 1
            i = j

    out = {
        "seed_max": seed_max,
        "cp2_checks": cp2_checks,
        "cp2_fails": cp2_fails,
        "recursion_checks": recursion_checks,
        "recursion_fails": recursion_fails,
        "control_reset_only_fires": control_reset_only_fires,
        "control_cp2_const2_fires": control_cp2_const2_fires,
        "chains_tested": chains_tested,
        "max_chain_M": max_M,
        "max_dprime_in_any_chain": max_dprime_in_chain,
        "witness_max_M": witness_max_M,
        "violations": viol,
        "draft_display_closest_approach_log2": (
            None if closest_B is None else
            float(round(__import__("math").log2(closest_B[0]), 3))),
        "draft_display_closest_row": (
            None if closest_B is None else
            {"seed": closest_B[1], "M": closest_B[2], "dO": closest_B[3],
             "dEv": closest_B[4], "Q0": closest_B[5]}),
        "controls_fired": (control_reset_only_fires > 0
                           and control_cp2_const2_fires > 0),
    }
    ok = (out["controls_fired"] and cp2_fails == 0 and recursion_fails == 0
          and viol["A"] == 0 and viol["C"] == 0 and viol["D"] == 0)
    out["result"] = "PASS" if ok else "FAIL"
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
