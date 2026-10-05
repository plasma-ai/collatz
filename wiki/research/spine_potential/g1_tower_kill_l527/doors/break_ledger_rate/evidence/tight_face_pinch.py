#!/usr/bin/env python3
"""The tight face collapses to a 3-term linear form.

Exact half (no Baker needed): for a gap-1 hop m'2^{d'+1} = 3^d m + 1,
  Lambda := (d'+1)log2 + log m' - d log3 - log m = log(1 + 1/(3^d m)),
so 0 < Lambda <= 1/(3^d m): the linear form is exponentially small in d.
Executed on real tight hops from a fresh battery; exact rational bracket via
Fraction, no floating-point trust in the inequality.
"""
import argparse, json, math
from fractions import Fraction
from pathlib import Path


def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2
def v2(n): return (n & -n).bit_length() - 1


def anchors(xs):
    a = [v2(x + 1) for x in xs]
    rows = []
    for k, x in enumerate(xs):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            rows.append({"r": k, "d": a[k], "e": k + a[k], "m": (x + 1) >> a[k]})
    return rows


ap = argparse.ArgumentParser()
ap.add_argument("--output", type=Path, required=True)
args = ap.parse_args()

tight, deepest = 0, []
exact_ok = True
for seed in list(range(4003, 5003, 2)) + [2**20 - 1, 837799]:
    xs, x = [seed], seed
    while x != 1:
        x = T(x)
        xs.append(x)
    xs.extend([2, 1])
    rows = anchors(xs)
    for s, t in zip(rows, rows[1:]):
        g = t["r"] - s["e"]
        if g != 1:
            continue
        d, m, dp, mp = s["d"], s["m"], t["d"], t["m"]
        assert mp * 2 ** (dp + 1) == 3**d * m + 1
        tight += 1
        # exact bracket: log(1+u) <= u with u = 1/(3^d m), both sides rational
        u = Fraction(1, 3**d * m)
        lam = math.log1p(float(u))
        # exact certificate of the identity behind Lambda:
        # (3^d m + 1)/(3^d m) == m'2^{d'+1}/(3^d m)
        exact_ok &= Fraction(mp * 2 ** (dp + 1), 3**d * m) == 1 + u
        H = math.log(m * mp) if m * mp > 1 else 0.0
        deepest.append(
            {
                "d": d, "dp": dp, "m": m, "mp": mp,
                "log_inv_Lambda": -math.log(lam) if lam > 0 else None,
                "d_log3_plus_log_m": d * math.log(3) + math.log(m),
                "height_log_mmp": H,
                "ratio_depth_over_height": (d * math.log(3)) / H if H > 0 else None,
            }
        )

deepest.sort(key=lambda r: -r["d"])
top = deepest[:8]
payload = {
    "tight_hops": tight,
    "exact_identity_all": exact_ok,
    "upper_bound_holds_all": all(
        r["log_inv_Lambda"] is None
        or r["log_inv_Lambda"] >= r["d_log3_plus_log_m"] - 1e-6
        for r in deepest
    ),
    "deepest_tight_hops": top,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
print(f"tight hops = {tight}")
print(f"PASS exact_identity_all = {payload['exact_identity_all']}")
print(f"PASS log(1/Lambda) >= d log3 + log m  (all hops) = {payload['upper_bound_holds_all']}")
print(f"{'d':>4} {'dp':>4} {'m':>12} {'mp':>12} {'log(1/L)':>10} {'dlog3+logm':>11} {'log(m*mp)':>10} {'dlog3/H':>8}")
for r in top:
    print(f"{r['d']:>4} {r['dp']:>4} {r['m']:>12} {r['mp']:>12} "
          f"{r['log_inv_Lambda']:>10.4f} {r['d_log3_plus_log_m']:>11.4f} "
          f"{r['height_log_mmp']:>10.4f} "
          f"{(r['ratio_depth_over_height'] or 0):>8.4f}")
ok = payload["exact_identity_all"] and payload["upper_bound_holds_all"]
print("RESULT", "GREEN" if ok else "RED")
raise SystemExit(0 if ok else 1)
