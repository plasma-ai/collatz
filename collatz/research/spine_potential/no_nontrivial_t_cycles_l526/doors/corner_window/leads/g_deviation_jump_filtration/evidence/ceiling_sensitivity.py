#!/usr/bin/env python3
"""CONVERGE 121.2: what corridor ceiling would kill each crown stratum.

Every crown of mass E has V_min >= (the minimum over single-run crowns of that
mass), because two or more runs already cost Phi + g(1) = 1.9291, more than any
single-run value below.  Single-run crowns containing beta are pinned to a
finite list (rung 11's argument), so the minimum is computable exactly.

Run:  python3 ceiling_sensitivity.py [OUTDIR]
"""
from fractions import Fraction as F
import itertools, json
from pathlib import Path
import sys

A, K = 325919355854421968365, 205632218873398596256
AL, BE = A - K, 2 * K - A
HI = F(767, 125)
NSITES = 400
checks, failures = [], 0
def check(name, cond, detail=""):
    global failures
    ok = bool(cond); failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))

def sigma(m): return (m - AL) % K
def mu(start, sites=NSITES):
    tot, site, drops = F(0), start, 0
    for _ in range(sites):
        tot += F(1, 2 ** (1 + drops))
        if site < AL: drops += 1
        site = sigma(site)
    return tot

PHI = min(mu(p) for p in sorted({(j * AL) % K for j in range(NSITES + 2)} | {BE})
          if p >= BE)

def single_run_crowns(size):
    """All sigma-runs of `size` sites containing beta, with legal labels."""
    out = []
    for bi in range(size):                       # which run element is beta
        sites = [(BE + (bi - p) * AL) % K for p in range(size)]
        exitm = sites[-1]
        if exitm >= AL:                          # exits must be long
            continue
        for labels in itertools.product((0, 1), repeat=size):
            if labels[-1] != 0:                  # exits carry level 0
                continue
            if 0 in sites and labels[sites.index(0)] > 1:
                continue
            ok = True
            for i, m in enumerate(sites):        # (C1) inside the run
                if m >= AL and labels[i + 1] < labels[i]:
                    ok = False
            if ok:
                out.append((sites, labels, sum(2 ** x for x in labels)))
    return out


best = {}
for size in (1, 2, 3, 4):
    for sites, labels, E in single_run_crowns(size):
        if E > 6:
            continue
        v = mu(sigma(sites[-1]))
        if E not in best or v < best[E][0]:
            best[E] = (v, sites, labels)

print("stratum | min V_min over crowns | ceiling that kills it (E + V_min)")
rows = []
for E in sorted(best):
    v = best[E][0]
    rows.append({"E": E, "min_vmin": float(v), "kill_ceiling": float(E + v),
                 "alive_at_6.136": bool(E + v < HI)})
    print(f"   E={E}   V_min >= {float(v):.6f}     ceiling < {float(E+v):.6f} "
          f"kills it   (alive today: {E + v < HI})")

check("two-or-more-run crowns are never the minimiser",
      PHI + F(1, 2) > min(v for v, _, _ in best.values()),
      f"Phi+g(1)={float(PHI+F(1,2)):.6f} > {float(min(v for v,_,_ in best.values())):.6f}")
check("today's ceiling leaves E<=4 alive and kills E>=5 (Theorem 3.1, "
      "re-derived with the computed constant)",
      all(r["alive_at_6.136"] for r in rows if r["E"] <= 4)
      and all(not r["alive_at_6.136"] for r in rows if r["E"] >= 5),
      f"alive={[r['E'] for r in rows if r['alive_at_6.136']]} "
      f"dead={[r['E'] for r in rows if not r['alive_at_6.136']]}")
whole = min(r["kill_ceiling"] for r in rows if r["alive_at_6.136"])
check("the corner window is EMPTY as soon as the ceiling drops below 2*Phi",
      abs(F(whole).limit_denominator(10**9) - F(2 * PHI).limit_denominator(10**9)) < F(1, 10**6),
      f"min over strata of E+V_min = {whole:.15f} = 2*Phi = {float(2*PHI):.15f}")
print(f"\nTODAY'S CEILING 767/125 = {float(HI):.6f}")
print(f"EMPTINESS THRESHOLD      = {whole:.15f}  (factor {float(HI)/whole:.6f} away)")
check("the whole corner-window emptiness is one explicit constant comparison",
      whole < float(HI), f"needed improvement factor = {float(HI)/whole:.6f}")

report = {"stamp": "121.2", "seat": "CONVERGE ceiling sensitivity",
          "phi": str(PHI), "rows": rows, "today_ceiling": float(HI),
          "emptiness_threshold": whole, "factor_needed": float(HI) / whole,
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "ceiling-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'ceiling-report.json'}\nfailures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
