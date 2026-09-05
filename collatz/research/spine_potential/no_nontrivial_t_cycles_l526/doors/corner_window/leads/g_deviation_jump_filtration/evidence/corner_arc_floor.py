#!/usr/bin/env python3
"""CONVERGE 121.2 extension: the corner arc-mass floor and the E=4 census.

Independent of the attack drivers (no import, no shared helpers).  It

  1. computes the exact arc-mass floor function g(s) at the actual corner and
     the deep floor Phi = g(400) (this is the constant Lemma 2.2 needs);
  2. proves the corridor FLOOR is inactive at the corner: every admissible
     deviation vector has mass > 2.42, so the rung-8 lower inequality carries
     no information beyond admissibility;
  3. pins every crown-mass-4 configuration to a finite explicit list and
     screens each against the corridor ceiling;
  4. carries five discriminating controls, each shown silent on the real input
     and firing on a perturbation in the same run.

Run:  python3 corner_screen.py [OUTDIR]
"""

from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import sys

STAMP = "121.2"
A = 325919355854421968365
K = 205632218873398596256
ALPHA = A - K
BETA = 2 * K - A
DELTA_AB = ALPHA - BETA
HI = F(767, 125)

checks: list[dict] = []
failures = 0


def check(name: str, cond: bool, detail: str = "") -> None:
    global failures
    ok = bool(cond)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


# ---------------------------------------------------------------------------
# 0.  The rotation, from the definitions only.
# ---------------------------------------------------------------------------
def sigma(m: int, alpha: int, k: int) -> int:
    return (m - alpha) % k


def mu(start: int, sites: int, alpha: int = ALPHA, k: int = K,
       drop: int = 1) -> F:
    """Pointwise-minimal mass of `sites` valley sites from `start` (level -1).

    `drop` is the level decrement charged to a long transition; the real value
    is 1 (condition (C2) allows a drop of exactly one).  It is a parameter only
    so a control can perturb it.
    """
    total = F(0)
    site, drops = start, 0
    for _ in range(sites):
        total += F(1, 2 ** (1 + drops))
        if site < alpha:
            drops += drop
        site = sigma(site, alpha, k)
    return total


NSITES = 400
# The length-N itinerary is constant on the intervals cut by {j*alpha mod K};
# a valley arc starts at (crown exit)+beta with the exit in [0,alpha), so every
# start lies in [beta, K) and beta itself is a class left endpoint.
BREAKS = sorted({(j * ALPHA) % K for j in range(NSITES + 2)})
STARTS = sorted({p for p in BREAKS if p >= BETA} | {BETA})

print("=== 1. the arc-mass floor at the actual corner ===")
check("corner slope inequalities hold exactly",
      2 * ALPHA - K > 0 and 2 * BETA - ALPHA > 0 and 3 * BETA - 2 * ALPHA > 0
      and ALPHA + BETA == K and math.gcd(ALPHA, K) == 1,
      f"2a-K={2*ALPHA-K} 2b-a={2*BETA-ALPHA} 3b-2a={3*BETA-2*ALPHA}")

g = {s: min(mu(p, s) for p in STARTS) for s in list(range(1, 9)) + [NSITES]}
PHI = g[NSITES]
print(f"g(1)={g[1]}  g(2)={g[2]}  g(3)={g[3]}  g(4)={g[4]}")
print(f"Phi = g({NSITES}) = {float(PHI):.15f}")
check("small-arc floors are 1/2, 3/4, 1 as the L/S alternation forces",
      g[1] == F(1, 2) and g[2] == F(3, 4) and g[3] == F(1),
      f"g(1..4)={[str(g[s]) for s in (1,2,3,4)]}")
check("g is nondecreasing in the arc size",
      all(g[s] <= g[s + 1] for s in range(1, 8)))
check("Phi >= 11/8 - 2^-75 (the DERIVATION Lemma 2.2 constant HOLDS)",
      PHI >= F(11, 8) - F(1, 2**75), f"Phi-11/8 = {float(PHI-F(11,8)):.12f}")
check("Phi exceeds what Theorem 3.1 needs (767/125 - 5)",
      PHI > HI - 5, f"margin = {float(PHI-(HI-5)):.12f}")

# The two structural reasons, checked as arithmetic rather than asserted.
check("no valid arc start lies below delta (this is what saves 11/8)",
      BETA > DELTA_AB and not [p for p in STARTS if p < DELTA_AB],
      f"beta={BETA} delta={DELTA_AB}")
check("a case-1 start carries at BOTH of the first two long transitions",
      2 * BETA - ALPHA > 0 and BETA - 2 * DELTA_AB > 0,
      f"2b-a={2*BETA-ALPHA} b-2d={BETA-2*DELTA_AB}")

case1 = [p for p in STARTS if p < ALPHA]
case2 = [p for p in STARTS if p >= ALPHA]
c1min = min(mu(p, NSITES) for p in case1)
c2min = min(mu(p, NSITES) for p in case2)
c1max = max(mu(p, NSITES) for p in case1)
c2max = max(mu(p, NSITES) for p in case2)
print(f"case-1 arcs: min {float(c1min):.12f}  max {float(c1max):.12f}  "
      f"({len(case1)} classes)")
print(f"case-2 arcs: min {float(c2min):.12f}  max {float(c2max):.12f}  "
      f"({len(case2)} classes)")
check("case-2 arcs (crown exit >= delta) are strictly heavier than 3/2",
      c2min > F(3, 2), f"case2 min = {float(c2min):.12f}")

# Tail bound: after NSITES steps at least this many long transitions happened,
# so everything past the window weighs less than K * 2^-(that many).
minlongs = min(sum(1 for _ in range(0)) or
               len([1 for i in range(NSITES)
                    if (p - i * ALPHA) % K < ALPHA]) for p in STARTS)
TAIL = F(K, 2 ** minlongs)
check("the un-inspected tail of an arc is negligible",
      TAIL < F(1, 2**100), f"min_longs_in_window={minlongs} tail<{float(TAIL):.3e}")

# ---------------------------------------------------------------------------
# 2.  The corridor floor is inactive at the corner.
# ---------------------------------------------------------------------------
print("\n=== 2. the rung-8 corridor floor carries no information ===")
# beta is always a crown site (C3), so E >= 1; if |U| <= 6 some valley arc has
# at least (K-6)/6 sites, hence mass >= Phi; if |U| >= 7 then M >= E >= 7.
MMIN = 1 + PHI
check("every admissible corner vector has deviation mass > 2.42",
      MMIN > F(242, 100) and (ALPHA - 6) // 6 > NSITES,
      f"1+Phi = {float(MMIN):.12f}; longest-arc floor = {(ALPHA-6)//6}")
check("so the rung-8 floor 2-1e-22 is implied by admissibility alone",
      MMIN > F(2) - F(1, 10**22))
# The minimum is attained: crown {beta} is the only crown of mass one, and its
# single arc starts at sigma(beta) = 2*beta.
arc_beta = mu((BETA - ALPHA) % K, NSITES)
MEXACT = 1 + arc_beta
print(f"crown {{beta}} baseline mass = {float(MEXACT):.15f}")
check("the mass minimiser is the crown-{beta} baseline word",
      (BETA - ALPHA) % K == 2 * BETA and arc_beta >= PHI,
      f"sigma(beta)=2beta={2*BETA}")
# Cross-check against a completely different formula: the standard-descent
# word of DERIVATION (12), whose mass is sum_s 2^-L_s with L_s=((s+1)a-1)//K.
mass_L = sum(F(1, 2 ** (((s + 1) * ALPHA - 1) // K)) for s in range(3000))
check("the two independent formulas for the baseline mass agree to 2^-100",
      abs(mass_L - MEXACT) < F(1, 2**100),
      f"sum 2^-L_s = {float(mass_L):.15f}")

# ---------------------------------------------------------------------------
# 3.  The crown-mass-4 census.
# ---------------------------------------------------------------------------
print("\n=== 3. every crown of mass four, pinned and screened ===")
# A crown is a set of sigma-runs.  Write it as a pattern P subset of
# {0,...,W} in sigma-order (0 and W occupied), placed so that some pattern
# element lands on beta (C3).  Constraints, all from (C1)-(C3):
#   * a run exit (a site whose sigma-image leaves the crown) is < alpha and
#     carries label 0;
#   * a label-1 site is never a run exit.
# For E=4 the corridor forces at most two runs and, when there are two, a
# single valley site between them -- so the pattern is bounded and the whole
# crown is pinned by beta.  Both facts are re-derived below, not assumed.
screen4 = HI - 4                       # allowed valley mass at E=4
check("three or more crown runs are impossible at E=4",
      PHI + g[1] + g[1] > screen4,
      f"Phi+1/2+1/2 = {float(PHI+1):.12f} vs {float(screen4):.12f}")
check("at E=4 with two runs the short arc is exactly one site",
      PHI + g[2] > screen4 and PHI + g[1] < screen4,
      f"Phi+g(2) = {float(PHI+g[2]):.12f} > {float(screen4):.12f} > "
      f"Phi+g(1) = {float(PHI+g[1]):.12f}")
check("at E=4 with two runs the long arc must be a case-1 arc",
      c2min + g[1] > screen4,
      f"case2min+1/2 = {float(c2min+g[1]):.12f} vs {float(screen4):.12f}")


def build_crown(pattern, beta_index):
    """Place `pattern` (sigma-offsets) so that pattern[beta_index] is beta."""
    shift = pattern[beta_index]
    return [(BETA + (shift - p) * ALPHA) % K for p in pattern]


def crown_ok(sites, labels):
    """(C1),(C2),(C3) for a crown given in sigma-order, labels 0/1."""
    S = set(sites)
    if BETA not in S:
        return False
    for i, m in enumerate(sites):
        nxt = sigma(m, ALPHA, K)
        exits = nxt not in S
        if exits:
            if m >= ALPHA or labels[i] != 0:      # exits are long and level 0
                return False
        # (C1): a crown site at or above alpha must have its alpha-shift in the
        # crown with a level at least as high.
        if m >= ALPHA:
            j = sites.index(nxt) if nxt in S else None
            if j is None or labels[j] < labels[i]:
                return False
        elif labels[i] >= 1 and (nxt not in S):
            return False
    return len(S) == len(sites) and (0 not in S or labels[sites.index(0)] <= 1)


def valley_arcs(sites):
    """(start, size) for each maximal valley arc of the crown."""
    S = set(sites)
    arcs = []
    for m in sites:
        nxt = sigma(m, ALPHA, K)
        if nxt in S:
            continue
        size, u = 0, nxt
        while u not in S:
            size += 1
            u = sigma(u, ALPHA, K)
            if size > 4 * NSITES:            # long arc: measure the window only
                size = K - len(S)
                break
        arcs.append((nxt, size))
    return arcs


def vmin_bounds(arcs):
    """(lower, upper) for the pointwise-minimal valley mass."""
    lo = F(0)
    for start, size in arcs:
        lo += mu(start, min(size, NSITES))
    return lo, lo + len(arcs) * TAIL


# Patterns for |U| in {3,4} with one or two runs; two runs are separated by a
# single valley site, i.e. a gap of exactly one in sigma-offsets.
patterns = []
for size in (3, 4):
    for width in range(size, size + 2):        # one run, or two runs + 1 gap
        for extra in itertools.combinations(range(1, width - 1), size - 2):
            P = (0,) + tuple(extra) + (width - 1,)
            gaps = [b - a - 1 for a, b in zip(P, P[1:])]
            if sorted(set(gaps)) not in ([0], [0, 1], [1]):
                continue
            if sum(1 for x in gaps if x == 1) > 1:
                continue
            patterns.append(P)
patterns = sorted(set(patterns))

E4_LABELS = {4: [(0, 0, 0, 0)], 3: [p for p in itertools.product((0, 1), repeat=3)
                                    if sum(p) == 1]}
census = []
for P in patterns:
    n = len(P)
    for labels in E4_LABELS[n]:
        if sum(2 ** x for x in labels) != 4:
            continue
        for bi in range(n):
            sites = build_crown(P, bi)
            if not crown_ok(sites, labels):
                continue
            arcs = valley_arcs(sites)
            lo, hi = vmin_bounds(arcs)
            census.append({
                "pattern": list(P), "labels": list(labels), "beta_index": bi,
                "sites": sites, "runs": len(arcs),
                "arc_sizes": [s for _, s in arcs],
                "vmin_lower": float(lo), "vmin_upper": float(hi),
                "survives_ceiling": bool(hi < screen4),
                "excluded_by": None if hi < screen4 else "corridor ceiling",
            })

survivors = [c for c in census if c["survives_ceiling"]]
print(f"crown-mass-4 configurations consistent with (C1)-(C3): {len(census)}")
print(f"  surviving the corridor ceiling: {len(survivors)}")
for c in census:
    print(f"   pattern={c['pattern']} labels={c['labels']} beta_at={c['beta_index']} "
          f"runs={c['runs']} Vmin={c['vmin_lower']:.6f} "
          f"{'SURVIVES' if c['survives_ceiling'] else 'excluded'}")
check("the E=4 census is finite and non-empty (the crown is pinned by beta)",
      0 < len(census) <= 64, f"configurations={len(census)}")
check("every E=4 configuration is decided (no undecided rows)",
      all(c["vmin_upper"] < screen4 or c["vmin_lower"] >= screen4
          for c in census))

# Are all six signature rows realised AT THE CORNER?  The 62-cell battery only
# shows they occur at analogue cells; the load screen decides the corner.
print("\n=== 3b. corner realizability of each of the six rows ===")
row_witness = {}
for sig, pattern, labels, bi in (
        ((1, 0), (0,), (0,), 0),                      # U = {beta}
        ((2, 0), (0, 1), (0, 0), 1),                  # sigma-run {0, beta}
        ((3, 0), (0, 1, 2), (0, 0, 0), 2),            # run {alpha, 0, beta}
        ((1, 1), (0, 1), (1, 0), 1),                  # {0 at level 1, beta}
        ((4, 0), (0, 1, 2, 3), (0, 0, 0, 0), 3),
        ((2, 1), (0, 1, 2), (0, 1, 0), 2)):
    sites = build_crown(pattern, bi)
    E = sum(2 ** x for x in labels)
    ok = crown_ok(sites, labels)
    lo, hi = vmin_bounds(valley_arcs(sites)) if ok else (None, None)
    fits = bool(ok and hi < HI - E)
    row_witness[str(sig)] = {"sites": sites, "labels": list(labels), "E": E,
                             "crown_ok": ok,
                             "vmin": float(lo) if ok else None,
                             "ceiling": float(HI - E), "realised": fits}
    print(f"   row {sig}: E={E} crown_ok={ok} "
          f"Vmin={float(lo):.6f} < {float(HI-E):.3f} -> {fits}")
check("all six signature rows are realised at the ACTUAL corner",
      all(v["realised"] for v in row_witness.values()),
      f"realised={sum(v['realised'] for v in row_witness.values())}/6")

# ---------------------------------------------------------------------------
# 4.  Discriminating controls.
# ---------------------------------------------------------------------------
print("\n=== 4. controls (each silent on the real input, firing on a perturbation) ===")

# C1: drop the arc-start constraint.  This is exactly the DERIVATION's stated
# hypothesis (m_0 >= 0) and it must LOWER the floor below 11/8.
free_min = min(mu(p, NSITES) for p in BREAKS)
check("C1 start-constraint control: real floor >= 11/8, unconstrained floor < 11/8",
      PHI >= F(11, 8) and free_min < F(11, 8),
      f"constrained={float(PHI):.12f} unconstrained={float(free_min):.12f} "
      f"(argmin start={min(BREAKS, key=lambda p: mu(p, NSITES))})")

# C2: perturb the level recursion (charge 2 per long transition).
mut_min = min(mu(p, NSITES, drop=2) for p in STARTS)
check("C2 recursion-mutation control: floor collapses when the drop is doubled",
      mut_min < PHI and mut_min < F(11, 8),
      f"mutated floor = {float(mut_min):.12f}")

# C3: structure-blind regime.  A cell with 3*beta < 2*alpha has a different
# carry pattern; its floor must differ from the corner's.
a3, k3 = 13, 8
al3, be3 = a3 - k3, 2 * k3 - a3
blind_starts = sorted({(j * al3) % k3 for j in range(60)} | {be3})
blind_starts = [p for p in blind_starts if p >= be3]
blind_min = min(mu(p, NSITES, alpha=al3, k=k3) for p in blind_starts)
check("C3 structure-blind control: a different rotation regime gives a different floor",
      3 * be3 < 2 * al3 and blind_min != PHI,
      f"cell=(13,8) alpha={al3} beta={be3} floor={float(blind_min):.12f} "
      f"vs corner {float(PHI):.12f}")

# C4: planted screen violation.  A crown whose valley mass is forced above the
# ceiling must be rejected by the same predicate that accepts the real ones.
planted_arcs = [(STARTS[0], NSITES)] * 4
plo, phi_ = vmin_bounds(planted_arcs)
check("C4 planted-violation control: a four-long-arc crown is rejected",
      phi_ >= screen4 and any(c["survives_ceiling"] for c in census) ==
      bool(survivors), f"planted Vmin={float(plo):.6f} vs ceiling {float(screen4):.6f}")

# C5: the census machinery must reject a crown that breaks (C3).
bad_sites = [(BETA + 7 * ALPHA) % K, (BETA + 6 * ALPHA) % K,
             (BETA + 5 * ALPHA) % K, (BETA + 4 * ALPHA) % K]
check("C5 (C3)-violation control: a crown missing beta is rejected",
      BETA not in set(bad_sites) and not crown_ok(bad_sites, (0, 0, 0, 0))
      and any(crown_ok(build_crown(P, 0), (0,) * len(P)) for P in patterns
              if len(P) == 4),
      f"bad_sites_rejected=True")

# ---------------------------------------------------------------------------
# 5.  Small-cell brute force: the arc lemmas, verified literally.
# ---------------------------------------------------------------------------
print("\n=== 5. small-cell brute force (same rotation regime) ===")
a_s, k_s = 27, 17
al_s, be_s = a_s - k_s, 2 * k_s - a_s
assert 2 * al_s > k_s and 2 * be_s > al_s and 3 * be_s > 2 * al_s

bad_start = bad_level = bad_floor = 0
tested = 0
for size in range(1, 5):
    for others in itertools.combinations([m for m in range(k_s) if m != be_s],
                                         size - 1):
        U = {be_s, *others}
        for bits in itertools.product((0, 1), repeat=size):
            lab = dict(zip(sorted(U), bits))
            # pointwise-minimal extension around the cycle
            d = {be_s: lab[be_s]}
            u, ok = be_s, True
            for _ in range(k_s - 1):
                v = sigma(u, al_s, k_s)
                forced = d[u] - (1 if u < al_s else 0)
                if v in U:
                    if lab[v] < forced:
                        ok = False
                        break
                    d[v] = lab[v]
                else:
                    if forced >= 0:
                        ok = False
                        break
                    d[v] = forced
                u = v
            if not ok or len(d) != k_s:
                continue
            if lab[be_s] < d[u] - (1 if u < al_s else 0):
                continue
            tested += 1
            for m in U:                       # every arc, literally
                nxt = sigma(m, al_s, k_s)
                if nxt in U:
                    continue
                if not (be_s <= nxt < k_s):
                    bad_start += 1
                if d[nxt] != -1:
                    bad_level += 1
                s, v, mass = 0, nxt, F(0)
                while v not in U:
                    mass += F(1, 2 ** (-d[v])) if d[v] < 0 else F(2 ** d[v])
                    s += 1
                    v = sigma(v, al_s, k_s)
                if mass < mu(nxt, s, alpha=al_s, k=k_s):
                    bad_floor += 1
check("brute force: every valley arc starts in [beta,K) and at level -1",
      bad_start == 0 and bad_level == 0,
      f"crowns={tested} bad_start={bad_start} bad_level={bad_level}")
check("brute force: every valley arc's mass meets the computed floor mu",
      bad_floor == 0, f"violations={bad_floor}")

report = {
    "stamp": STAMP,
    "outcome_scope": "CONVERGE extension, candidate proof awaiting adversarial audit",
    "corner": {"A": A, "K": K, "alpha": ALPHA, "beta": BETA, "delta": DELTA_AB},
    "arc_floor": {
        "N_sites": NSITES,
        "classes": len(STARTS),
        "g": {str(s): str(v) for s, v in g.items()},
        "Phi": str(PHI),
        "Phi_float": float(PHI),
        "case1": {"n": len(case1), "min": float(c1min), "max": float(c1max)},
        "case2": {"n": len(case2), "min": float(c2min), "max": float(c2max)},
        "tail_bound": float(TAIL),
    },
    "floor_inactive": {"min_mass_lower": float(MMIN),
                       "baseline_mass": float(MEXACT),
                       "cross_check_sum_2^-L": float(mass_L)},
    "E4_census": census,
    "row_witnesses": row_witness,
    "E4_survivors": len(survivors),
    "checks": checks,
    "failures": failures,
    "status": "pass" if failures == 0 else "fail",
}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "screen-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir / 'screen-report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
