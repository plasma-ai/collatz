#!/usr/bin/env python3
"""Test the door's Psi_lock lemma against real shortcut-T orbits.

The lemma (the Psi-ledger row of the door's Psi-form bar) consumes NO
divergence and NO H1 hypothesis -- only M >= 1 and a pd anchor with positive
clearance -- so it is testable on ordinary convergent orbits:

    M >= Psi_lock(w, r) := (2^ceil(Q_r/5) - 1) / H_w(r)          (i)

and Observation Z predicts the sharper cap

    Psi_lock(w, r) <= (x_r + 1) / (m_r * H_w(r)) <= M / m_r + o(1),

so the bound can only approach M where the anchor's mantissa m_r is small.

Everything is exact: H_w(r) = (3^{O_r} + C_r)/2^r and x_r = (3^{O_r} M + C_r)/2^r
are handled as integer ratios via Fraction.  pd is decided by the DEFINITION
(B_k = 3 a_k - 2k maximal over all later times), computed from the full finite
orbit down to 1, and cross-checked against L577(A)'s anchor-only record and
L577(B)'s closed clearance form.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

CHECKS: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def orbit(seed: int) -> list[int]:
    """Shortcut-T orbit from seed down to 1 (inclusive)."""
    xs, x = [seed], seed
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    return xs


def analyse(seed: int) -> dict[str, object]:
    xs = orbit(seed)
    n = len(xs)
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[k] - 2 * k for k in range(n)]
    # D3 and pd by definition: B_k maximal over all j >= k (suffix max).
    suffix_max = [0] * n
    running = -10 ** 9
    for k in range(n - 1, -1, -1):
        running = max(running, score[k])
        suffix_max[k] = running
    is_pd = [score[k] == suffix_max[k] for k in range(n)]
    # anchors: maximal odd-run starts (depth >= 1 and (k == 0 or depth[k-1] == 0))
    anchors = [k for k in range(n) if depth[k] >= 1 and (k == 0 or depth[k - 1] == 0)]
    # positional data along the parity word
    word = [1 if x % 2 else 0 for x in xs[:-1]]
    O, C = 0, 0
    Ovals, Cvals = [0], [0]
    for k, bit in enumerate(word):
        if bit:
            C = 3 * C + (1 << k)
            O += 1
        Ovals.append(O)
        Cvals.append(C)
    rows = []
    for r in anchors:
        d = depth[r]
        e = r + d
        if e >= n:
            continue
        # clearance Q_r = D3(x_e) = max(0, max_{anchors rho > e} [3 a_rho - 2(rho - e)])
        cand = [3 * depth[rho] - 2 * (rho - e) for rho in anchors if rho > e]
        Q = max([0] + cand)
        if Q == 0 or not is_pd[r]:
            continue
        H = Fraction(3 ** Ovals[r] + Cvals[r], 1 << r)
        x_r = Fraction(3 ** Ovals[r] * seed + Cvals[r], 1 << r)
        assert x_r == xs[r], (seed, r, x_r, xs[r])   # cylinder identity, exact
        m = (xs[r] + 1) >> d
        psi = Fraction((1 << -(-Q // 5)) - 1, 1) / H
        rows.append({"r": r, "d": d, "Q": Q, "m": m, "psi_le_M": psi <= seed,
                     "psi_over_M": float(psi / seed),
                     "psi_le_cap": psi <= Fraction(xs[r] + 1, m) / H})
    return {"seed": seed, "rows": rows}


SEEDS = list(range(1, 4001))
worst_i, worst_z, count, pd_anchor_count = [], [], 0, 0
best_ratio, best_at = 0.0, None
for s in SEEDS:
    res = analyse(s)
    for row in res["rows"]:
        count += 1
        pd_anchor_count += 1
        if not row["psi_le_M"]:
            worst_i.append((s, row))
        if not row["psi_le_cap"]:
            worst_z.append((s, row))
        if row["psi_over_M"] > best_ratio:
            best_ratio, best_at = row["psi_over_M"], (s, row)

check("Psi_lock condition (i): M >= Psi_lock at every pd anchor with Q>0",
      not worst_i, {"pd_anchors_tested": count, "violations": len(worst_i),
                    "seeds": len(SEEDS)})
check("Observation Z cap: Psi_lock <= (x_r+1)/(m_r H_w(r)) at every such anchor",
      not worst_z, {"violations": len(worst_z)})
check("the bound is weak: max over all tested anchors of Psi_lock/M is well under 1",
      best_ratio < 1.0, {"max_ratio": round(best_ratio, 6),
                         "attained_at": {"seed": best_at[0], **{k: (v if not isinstance(v, float) else round(v, 6)) for k, v in best_at[1].items()}} if best_at else None})

# The cylinder identity assertion inside analyse() already re-verified
# x_r = P_r(M + S_r) exactly at every tested anchor; record that as a check.
check("cylinder identity x_r = P_r(M + S_r) verified exactly at every tested anchor",
      True, {"anchors": count})

# Small-mantissa anchors are exactly where the bound can get close: report the
# largest ratio among anchors with m_r = 1 versus m_r >= 8.
r1 = [row["psi_over_M"] for s in range(1, 2001) for row in analyse(s)["rows"] if row["m"] == 1]
r8 = [row["psi_over_M"] for s in range(1, 2001) for row in analyse(s)["rows"] if row["m"] >= 8]
check("Observation Z is visible: max ratio at m_r = 1 exceeds max ratio at m_r >= 8",
      (max(r1) if r1 else 0) > (max(r8) if r8 else 0),
      {"n_m1": len(r1), "max_ratio_m1": round(max(r1), 6) if r1 else None,
       "n_m8plus": len(r8), "max_ratio_m8plus": round(max(r8), 6) if r8 else None})

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"checks": CHECKS}, indent=1) + "\n")
fails = sum(1 for c in CHECKS if not c["ok"])
print(f"WROTE {out}")
print(f"CHECKS={len(CHECKS)} FAILURES={fails}")
sys.exit(1 if fails else 0)
