#!/usr/bin/env python3
"""Rung 12: the exact weighted-mass coordinate and the FOUR-crown census.

Rung 8's term identity is exact and elementary:
    W_s = 3^(K-1-s) 2^(E_s),  and  W_s^K = 3^(K(K-1)) 2^(t+As) / (3^(Ks) 2^(r_s))
because K E_s = A s + t - r_s.  Hence W_s = 3^(K-1) R^(s/K) 2^((t-r_s)/K) with
R = 2^A/3^K >= 1, and since r_s = K-1-m and t = alpha-1,

    rho(w) = 3^(K-1) * sum_s R^(s/K) 2^((m-beta)/K) 2^(d_m)  >=  3^(K-1) * M_w,
    M_w := sum_m 2^(d_m) * w(m),   w(m) = 2^((m-beta)/K) in [3/4, 3/2).

So a closure rho = x Delta obeys  M_w <= 3x/T <= 3 X*/t0 -- the EXACT
Archimedean corridor.  The census below applies that corridor to the crown,
enumerating one- and two-run crowns in BOTH orientations with exact
per-configuration short arcs (an earlier version priced every arc at the
400-site floor WAF, which is not a floor for a short arc, and missed the
two-run gap-one crown {beta, 2beta-alpha}; the audit control below shows
exactly how it was hidden).  Result: exactly FOUR crowns survive.
"""
from decimal import Decimal, getcontext
import itertools, json
from pathlib import Path
import sys

getcontext().prec = 60
A, K = 325919355854421968365, 205632218873398596256
AL, BE = A - K, 2 * K - A
T0 = 11235001691093021257301          # t0, the certified corner floor (L619 row)
XSTAR = 17233559145553948757361       # X*, L619 / L230
LN2 = Decimal(2).ln()
NSITES = 400
checks, failures = [], 0
def check(name, cond, detail=""):
    global failures
    ok = bool(cond); failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))

def w(m): return (Decimal(m - BE) / Decimal(K) * LN2).exp()
def sigma(m): return (m - AL) % K
def min_arc(start, nsites):
    """Pointwise-minimal weighted arc mass: start at level -1, drop 1 per wrap."""
    tot, site, drops = Decimal(0), start, 0
    for _ in range(nsites):
        tot += w(site) / Decimal(2) ** (1 + drops)
        if site < AL: drops += 1
        site = sigma(site)
    return tot

WMIN, WMAX = w(0), w(K - 1)
CEIL = Decimal(3) * Decimal(XSTAR) / Decimal(T0)      # >= 3 X*/T, a valid ceiling
print(f"weights w(m) in [{WMIN:.12f}, {WMAX:.12f}], w(beta)={w(BE):.12f}")
print(f"EXACT corridor ceiling:  M_w <= {CEIL:.12f}")
check("w(beta)=1 and the weight range is [3/4, 3/2) to 4 decimals",
      abs(w(BE) - 1) < Decimal("1e-50")
      and Decimal("0.7500") < WMIN < Decimal("0.7501")
      and Decimal("1.4999") < WMAX < Decimal("1.5001"),
      f"w(0)={WMIN:.12f} w(K-1)={WMAX:.12f}")

# --- the weighted arc floor (valid for arcs of >= NSITES sites) ----------
breaks = sorted({(j * AL) % K for j in range(NSITES + 2)})
starts = sorted({p for p in breaks if p >= BE} | {BE})
WAF = None
for i, p in enumerate(starts):
    nxt = starts[i + 1] if i + 1 < len(starts) else K
    lo = min_arc(p, NSITES) * (Decimal(-(nxt - p)) / Decimal(K) * LN2).exp()
    WAF = lo if WAF is None or lo < WAF else WAF
print(f"weighted long-arc floor WAF = {WAF:.12f}  (arcs of >= {NSITES} sites)")

# --- the baseline: crown {beta}, the unique E=1 crown -------------------
base = w(BE) + min_arc(sigma(BE), NSITES)
check("the minimal admissible vector sits at the corridor floor M_w ~ 3",
      abs(base - 3) < Decimal("1e-30"),
      f"crown-{{beta}} baseline M_w = {base:.24f}")

# --- strata bounds (single long arc: valid for ANY number of runs) ------
def crown_floor(E, dbeta):
    return Decimal(2 ** dbeta) + WMIN * Decimal(E - 2 ** dbeta)
E4 = min(crown_floor(4, 0), crown_floor(4, 1)) + WAF
check("CROWN MASS FOUR IS EXCLUDED (hence E <= 3, hence <= 3 crown sites)",
      E4 > CEIL, f"E=4 floor {E4:.12f} > ceiling {CEIL:.12f} "
                 f"(margin {E4-CEIL:.12f})")
check("two-run crowns with BOTH arcs >= 400 sites are excluded",
      crown_floor(2, 0) + 2 * WAF > CEIL,
      f"1.75 + 2*WAF = {crown_floor(2,0) + 2*WAF:.12f} > {CEIL:.12f}")
check("three-run crowns are excluded: 1 + 2*(3/4) + WAF + 2*(1/2) > ceiling",
      Decimal(1) + 2 * WMIN + WAF + 1 > CEIL,
      f"{Decimal(1) + 2*WMIN + WAF + 1:.12f} > {CEIL:.12f}")

# --- the census: one- and two-run crowns, exact short arcs --------------
def legal_run(sites, labels):
    if sites[-1] >= AL: return False            # exit must be a wrap site
    if labels[-1] != 0: return False            # exit label 0 (C2 vs valley)
    for i, m in enumerate(sites[:-1]):
        if m >= AL and labels[i+1] < labels[i]: return False   # C1 non-wrap
        if m < AL and labels[i+1] < labels[i] - 1: return False  # C2 wrap
    if 0 in sites and labels[sites.index(0)] > 1: return False  # C3
    return True

def enumerate_census(exit_rule=True):
    """All 1-run and 2-run crown configurations with floor <= CEIL.
    exit_rule=False drops the exit-label-0 rule (mutation control)."""
    def legal(sites, labels):
        if sites[-1] >= AL: return False
        if exit_rule and labels[-1] != 0: return False
        for i, m in enumerate(sites[:-1]):
            if m >= AL and labels[i+1] < labels[i]: return False
            if m < AL and labels[i+1] < labels[i] - 1: return False
        if 0 in sites and labels[sites.index(0)] > 1: return False
        return True
    out = []
    # one run containing beta
    for size in (1, 2, 3):
        for bpos in range(size):
            end = (BE - (size - 1 - bpos) * AL) % K
            sites = [(end + (size - 1 - i) * AL) % K for i in range(size)]
            for labels in itertools.product((0, 1), repeat=size):
                E = sum(2 ** x for x in labels)
                if E > 3 or not legal(sites, labels): continue
                crown = sum(Decimal(2 ** l) * w(m) for m, l in zip(sites, labels))
                floor = crown + min_arc(sigma(sites[-1]), NSITES)
                if floor <= CEIL:
                    out.append(("1run", sites, list(labels), floor))
    # two runs: run1 contains beta; short gap swept on EITHER side
    for s1 in (1, 2):
        for bpos in range(s1):
            end1 = (BE - (s1 - 1 - bpos) * AL) % K
            r1 = [(end1 + (s1 - 1 - i) * AL) % K for i in range(s1)]
            first1 = r1[0]
            for s2 in (1, 2):
                if s1 + s2 > 3: continue
                for g in range(1, 800):          # short arc AFTER run1's exit
                    e2f = (end1 - (g + 1) * AL) % K
                    r2 = [(e2f - i * AL) % K for i in range(s2)]
                    if BE in r2: continue
                    for lab1 in itertools.product((0, 1), repeat=s1):
                        for lab2 in itertools.product((0, 1), repeat=s2):
                            E = sum(2**x for x in lab1) + sum(2**x for x in lab2)
                            if E > 3: continue
                            if not (legal(r1, list(lab1)) and legal(r2, list(lab2))): continue
                            crown = (sum(Decimal(2**l)*w(m) for m, l in zip(r1, lab1))
                                   + sum(Decimal(2**l)*w(m) for m, l in zip(r2, lab2)))
                            floor = crown + min_arc(sigma(end1), g) + min_arc(sigma(r2[-1]), NSITES)
                            if floor <= CEIL:
                                out.append(("2run-fwd", r1 + r2, list(lab1)+list(lab2), floor))
                    if min_arc(sigma(end1), g) > Decimal("2.4"): break
                for h in range(1, 800):          # short arc BEFORE run1's start
                    e2 = (first1 + (h + 1) * AL) % K
                    r2 = [(e2 + (s2 - 1 - i) * AL) % K for i in range(s2)]
                    if BE in r2: continue
                    for lab1 in itertools.product((0, 1), repeat=s1):
                        for lab2 in itertools.product((0, 1), repeat=s2):
                            E = sum(2**x for x in lab1) + sum(2**x for x in lab2)
                            if E > 3: continue
                            if not (legal(r1, list(lab1)) and legal(r2, list(lab2))): continue
                            crown = (sum(Decimal(2**l)*w(m) for m, l in zip(r1, lab1))
                                   + sum(Decimal(2**l)*w(m) for m, l in zip(r2, lab2)))
                            floor = crown + min_arc(sigma(e2), h) + min_arc(sigma(end1), NSITES)
                            if floor <= CEIL:
                                out.append(("2run-bwd", r2 + r1, list(lab2)+list(lab1), floor))
                    if min_arc(sigma(e2), h) > Decimal("2.4"): break
    return sorted(out, key=lambda r: r[3])

survivors = enumerate_census()
print(f"\nsurviving crown configurations: {len(survivors)}")
for kind, sites, labels, floor in survivors:
    print(f"   {kind} labels={labels} floor={floor:.9f}")
M4 = (2 * BE - AL) % K
expect = [("1run", [BE], [0]), ("1run", [0, BE], [0, 0]),
          ("2run-fwd", [BE, M4], [0, 0]), ("1run", [0, BE], [1, 0])]
got = [(k, [int(s) for s in ss], ll) for k, ss, ll, _ in survivors]
check("the census is EXACTLY the four crowns {b}, {0,b}(0,0), {b,2b-a}(0,0), {0,b}(1,0)",
      got == expect, f"got {[(k, l) for k, s, l in got]}")
check("the fourth crown's floor is 13/3-ish, well under the ceiling",
      abs(survivors[2][3] - Decimal(13) / 3) < Decimal("1e-9")
      and survivors[2][3] < CEIL - Decimal("0.26"),
      f"floor={survivors[2][3]:.12f} vs 13/3={Decimal(13)/3:.12f}, ceiling {CEIL:.9f}")

# --- controls (each silent on the real input, firing on its perturbation) ---
c4 = w(BE) + w(M4)
hidden = c4 + 2 * WAF
check("CONTROL fires: pricing the 4th crown's arcs at 2*WAF wrongly excludes it",
      hidden > CEIL and survivors[2][3] <= CEIL,
      f"2*WAF-style floor {hidden:.9f} > ceiling, exact floor {survivors[2][3]:.9f} <= ceiling")
mutated = enumerate_census(exit_rule=False)
check("CONTROL fires: dropping the exit-label-0 rule admits spurious crowns",
      len(mutated) > len(survivors),
      f"mutated census has {len(mutated)} rows vs {len(survivors)} real")

report = {"stamp": "121.2-corrected", "seat": "REVIEW-corrected census (rung 12)",
          "ceiling": str(CEIL), "WAF": str(WAF), "baseline_Mw": str(base),
          "E4_floor": str(E4),
          "survivors": [{"kind": k, "sites": [str(s) for s in ss],
                         "labels": ll, "floor": str(fl)}
                        for k, ss, ll, fl in survivors],
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "weighted-census-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir/'weighted-census-report.json'}\nfailures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
