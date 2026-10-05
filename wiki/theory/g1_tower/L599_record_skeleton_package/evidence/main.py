#!/usr/bin/env python3
"""Evidence for the record-skeleton package (L599).

Independent implementation (no code shared with any census or attack
driver). All verdicts exact-integer; the orbit is run to 1 plus a
64-step buffer so every future max is attained inside the window.

Items checked (statement parts (a)-(g); (h) rides by citation and is
checked where it lives):
  (a) mandatory decrement rate: B_t <= 3 log2(x_0+1) - c t, exact form
      2^(a_t + t) <= 3^t (x_0+1), at EVERY time of every orbit;
  (b) financing horizon: at EVERY anchor i (every Q_i = 0 anchor
      included), the first attainer of
      M = max_{h>i} B_{rho_h} is the first pd anchor after i, and
      Q_i = max(0, 3 d_j - 2 (rho_j - e_i)); for consecutive pd anchors
      the witness windows [e_i, rho_j] are pairwise disjoint;
  (c) clearance cap at pd anchors: Q_i <= 5 d_i (and d_i <= log2(x+1)
      trivially, 2^{d_i} <= x_{rho_i}+1);
  (d) carry tax: THEOREM U exact at every hop; the telescoped product
      prod f_i < H+1 (exact rationals) on the pre-periodic hop range;
  (e) last-argmax-is-pd: EVERY attainer of M is pd;
  (f) pd-reset propagation (positive face, tie-safe): at Q_i > 0 the
      immediate reset term attains the max IFF the next anchor is pd;
  (g) terminal-reset deferral inflation: consecutive pd anchors i < j
      with Q_i > 0 and h the anchor immediately preceding j:
      3 d_j - 2 g_h = Q_i + 2 (e_h - e_i).

Mutation controls (each MUST fire):
  M1 (a) without the 3^t factor;
  M2 (b) "first attainer = first depth->=2 anchor";
  M3 (f) the iff asserted at Q_i = 0 as well;
  M4 (g) with the deferral term 2(e_h - e_i) dropped.

Run: bare `python3 main.py` sweeps odd seeds 3..2000 plus the fixed
extras (1,003 orbits, under a second); `python3 main.py 20000` is the
full documented run (10,003 orbits, a few seconds). Prints a JSON
verdict; exit 0 iff zero failures and all four controls fire.
"""

import json
import sys
from fractions import Fraction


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
    seed_max = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000
    extras = [27, 703, 26623, 908577341, (1 << 20) - 1, (1 << 31) - 1]
    seeds = list(range(3, seed_max + 1, 2)) + [e for e in extras
                                               if e > seed_max]
    counts = {k: 0 for k in
              ["a", "b_first", "b_identity", "b_disjoint", "c", "d_thmU",
               "d_telescope", "e", "f", "g"]}
    fails = {k: 0 for k in counts}
    ctrl = {"M1": 0, "M2": 0, "M3": 0, "M4": 0}

    for n in seeds:
        xs = orbit_to_one(n)
        t1 = xs.index(1)
        W = len(xs)
        a = [v2(x + 1) for x in xs]
        B = [3 * a[k] - 2 * k for k in range(W)]
        suf = [0] * W          # max_{j>=k} B_j inside the window
        m = B[-1]
        for k in range(W - 1, -1, -1):
            m = max(m, B[k])
            suf[k] = m
        pd = [B[k] == suf[k] for k in range(W)]
        x0u = n + 1
        # (a) decrement rate at every usable time (suffix exact to t1+60)
        for t in range(min(W, t1 + 32)):
            counts["a"] += 1
            if (1 << (a[t] + t)) > (3 ** t) * x0u:
                fails["a"] += 1
            if (1 << (a[t] + t)) > x0u:
                ctrl["M1"] += 1
        # anchors with exits inside the reliable window
        anchors = [r for r in range(W)
                   if a[r] >= 1 and (r == 0 or a[r - 1] == 0)
                   and r + a[r] <= t1 + 8]
        rows = []
        for r in anchors:
            d = a[r]
            e = r + d
            Q = max(0, suf[e] + 2 * e)
            rows.append((r, d, e, Q))
        # pd anchors (by index into rows)
        pd_rows = [i for i, (r, d, e, Q) in enumerate(rows) if pd[r]]
        # (b)+(e)+(f): per-anchor scans
        for i in range(len(rows) - 1):
            r_i, d_i, e_i, Q_i = rows[i]
            later = rows[i + 1:]
            M = max(B[rr] for (rr, _, _, _) in later)
            attainers = [t for t, (rr, _, _, _) in enumerate(later)
                         if B[rr] == M]
            first_at = later[attainers[0]]
            # first pd anchor after i
            pd_after = [t for t, (rr, _, _, _) in enumerate(later) if pd[rr]]
            counts["b_first"] += 1
            if not pd_after or attainers[0] != pd_after[0]:
                fails["b_first"] += 1
            # control M2: first depth>=2 anchor instead of first pd
            deep_after = [t for t, (_, dd, _, _) in enumerate(later)
                          if dd >= 2]
            if not deep_after or attainers[0] != deep_after[0]:
                ctrl["M2"] += 1
            # (b) identity, at EVERY anchor including Q_i = 0
            rj, dj, ej, Qj = first_at
            counts["b_identity"] += 1
            if Q_i != max(0, 3 * dj - 2 * (rj - e_i)):
                fails["b_identity"] += 1
            # (e) every attainer is pd
            for t in attainers:
                counts["e"] += 1
                if not pd[later[t][0]]:
                    fails["e"] += 1
            # (f) positive face iff (unclipped equality — at Q_i > 0 the
            # clip is idle); M3 fires where the iff would fail at Q_i = 0
            rn, dn, en, Qn = rows[i + 1]
            g_i = rn - e_i
            reset_attains = (3 * dn - 2 * g_i == Q_i)
            if Q_i > 0:
                counts["f"] += 1
                if reset_attains != pd[rn]:
                    fails["f"] += 1
            else:
                if reset_attains != pd[rn]:
                    ctrl["M3"] += 1
        # (c) clearance cap at pd anchors
        for i in pd_rows:
            r_i, d_i, e_i, Q_i = rows[i]
            counts["c"] += 1
            if Q_i > 5 * d_i or (1 << d_i) > xs[r_i] + 1:
                fails["c"] += 1
        # (d) THEOREM U per hop + telescope on pre-periodic hops
        prod = Fraction(1)
        hops = 0
        for i in range(len(rows) - 1):
            r_i, d_i, e_i, _ = rows[i]
            rn, dn, en, _ = rows[i + 1]
            if rn > t1:
                break
            g_i = rn - e_i
            m_i = (xs[r_i] + 1) >> d_i
            m_n = (xs[rn] + 1) >> dn
            counts["d_thmU"] += 1
            if m_n * (1 << (dn + g_i)) != (3 ** d_i) * m_i + (1 << g_i) - 1:
                fails["d_thmU"] += 1
            prod *= Fraction((3 ** d_i) * m_i + (1 << g_i) - 1,
                             (3 ** d_i) * m_i)
            hops += 1
        if hops:
            counts["d_telescope"] += 1
            if prod >= hops + 1:
                fails["d_telescope"] += 1
        # (g) deferral inflation over consecutive pd anchors
        for u in range(len(pd_rows) - 1):
            i, j = pd_rows[u], pd_rows[u + 1]
            r_i, d_i, e_i, Q_i = rows[i]
            rj, dj, ej, Qj = rows[j]
            if Q_i <= 0:
                continue
            rh, dh, eh, Qh = rows[j - 1]      # anchor immediately before j
            g_h = rj - eh
            counts["g"] += 1
            if 3 * dj - 2 * g_h != Q_i + 2 * (eh - e_i):
                fails["g"] += 1
            if 3 * dj - 2 * g_h != Q_i:         # mutated law (term dropped)
                ctrl["M4"] += 1
        # (b) disjoint windows for consecutive pd anchors
        for u in range(len(pd_rows) - 1):
            i, j = pd_rows[u], pd_rows[u + 1]
            counts["b_disjoint"] += 1
            # window of i is [e_i, rho_j]; window of j starts at e_j > rho_j
            if not rows[j][2] > rows[j][0]:
                fails["b_disjoint"] += 1

    out = {
        "seeds": len(seeds), "seed_max": seed_max,
        "counts": counts, "fails": fails, "controls": ctrl,
        "all_controls_fired": all(v > 0 for v in ctrl.values()),
    }
    ok = out["all_controls_fired"] and all(v == 0 for v in fails.values())
    out["result"] = "PASS" if ok else "FAIL"
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
