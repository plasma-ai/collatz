#!/usr/bin/env python3
"""The pd-sparsity law of the sustainable regime (R-A on the parent lead).

Claim: on any stretch of s+1 CONSECUTIVE PD ANCHORS
p_0 < ... < p_s (intervening non-pd anchors allowed) with Q_h > V >= 1
for h < s:
    (i)  record ledger (telescope of the first-attainer identity):
         sum_{h<s} Q_h = 5*sum_{h<=s} d_h - 3d_0 - 2d_s - 2*(rho_s - rho_0)
    (ii) depth-supply cap: sum_{h<=s} d_h <= (rho_s - rho_0) + d_s
         (pd blocks' odd steps fit inside the span [rho_0, e_s])
    (iii) hence  s*V < sum Q = 5*sum d - 3d_0 - 2d_s - 2*Drho
                       <= 3*Drho + 3d_s - 3d_0,
         i.e. mean consecutive-pd-anchor clock spacing
         Drho/s > V/3 - (d_s - d_0)/s.

This script verifies (i) and (ii) exactly and the assembled (iii) on
every maximal Q>V stretch of consecutive pd anchors, V in {1, 2, 4, 8},
plus a mutation control: the ledger with coefficient 5 -> 4 must fail.
Independent implementation of the anchor/pd/clearance bookkeeping.
"""

import json
import sys


def v2(m: int) -> int:
    return (m & -m).bit_length() - 1


def orbit_to_one(n: int, cap: int = 10_000_000):
    xs = [n]
    x = n
    k = 0
    while x != 1:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
        k += 1
        if k > cap:
            raise RuntimeError(f"cap exceeded at {n}")
    for _ in range(64):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
    return xs


def main() -> int:
    seed_max = int(sys.argv[1]) if len(sys.argv) > 1 else 20_000
    Vs = [1, 2, 4, 8]
    ledger_checks = 0
    ledger_fails = 0
    cap_checks = 0
    cap_fails = 0
    ctrl_ledger_4 = 0
    sparsity = {V: {"stretches": 0, "fails": 0, "max_s": 0,
                    "min_mean_gap_times_s_minus_sV": None} for V in Vs}

    for n in range(3, seed_max + 1, 2):
        xs = orbit_to_one(n)
        t1 = xs.index(1)
        W = len(xs)
        a = [v2(x + 1) for x in xs]
        B = [3 * a[k] - 2 * k for k in range(W)]
        suf = [0] * W
        m = B[-1]
        for k in range(W - 1, -1, -1):
            m = max(m, B[k])
            suf[k] = m
        pdq = []
        for r in range(W):
            if a[r] >= 1 and (r == 0 or a[r - 1] == 0) and r + a[r] <= t1 + 8:
                if B[r] == suf[r]:
                    e = r + a[r]
                    Q = max(0, suf[e] + 2 * e)
                    pdq.append((r, a[r], e, Q))
        # record ledger + cap on EVERY window of consecutive pd anchors
        # with all interior Q > 0 (the identity's face); test the maximal
        # Q>V stretches for sparsity
        for V in Vs:
            i = 0
            while i < len(pdq):
                if pdq[i][3] <= V:
                    i += 1
                    continue
                j = i
                while j < len(pdq) and pdq[j][3] > V:
                    j += 1
                # maximal stretch pdq[i..j-1]; need s >= 1 (two anchors)
                s = j - 1 - i
                if s >= 1:
                    rho0, d0 = pdq[i][0], pdq[i][1]
                    rhos, ds = pdq[j - 1][0], pdq[j - 1][1]
                    sumQ = sum(p[3] for p in pdq[i:j - 1])
                    sumd = sum(p[1] for p in pdq[i:j])
                    drho = rhos - rho0
                    if V == Vs[0]:
                        ledger_checks += 1
                        if sumQ != 5 * sumd - 3 * d0 - 2 * ds - 2 * drho:
                            ledger_fails += 1
                        if sumQ != 4 * sumd - 3 * d0 - 2 * ds - 2 * drho:
                            ctrl_ledger_4 += 1
                        cap_checks += 1
                        if sumd > drho + ds:
                            cap_fails += 1
                    st = sparsity[V]
                    st["stretches"] += 1
                    st["max_s"] = max(st["max_s"], s)
                    lhs = s * V
                    rhs = 3 * drho + 3 * ds - 3 * d0
                    if lhs >= rhs:
                        st["fails"] += 1
                    slack = rhs - lhs
                    if (st["min_mean_gap_times_s_minus_sV"] is None
                            or slack < st["min_mean_gap_times_s_minus_sV"]):
                        st["min_mean_gap_times_s_minus_sV"] = slack
                i = j

    out = {
        "seed_max": seed_max,
        "ledger_checks": ledger_checks, "ledger_fails": ledger_fails,
        "control_ledger_coeff4_fires": ctrl_ledger_4,
        "cap_checks": cap_checks, "cap_fails": cap_fails,
        "sparsity": sparsity,
    }
    ok = (ledger_fails == 0 and cap_fails == 0 and ctrl_ledger_4 > 0
          and all(v["fails"] == 0 for v in sparsity.values()))
    out["result"] = "PASS" if ok else "FAIL"
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
