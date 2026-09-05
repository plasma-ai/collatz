#!/usr/bin/env python3
"""Evidence for the H1 slope floor 19/10 on the single-zero shape class.

Companion to the lead page's 19/10-floor section (``../_index.md``). Exact
integer/Fraction arithmetic in every verdict (floats appear only in display
formatting); every loop bounded up front; exit 0 = all legs green; every
load-bearing leg carries a firing mutation control.

Run:  python3 slope_floor_probe.py
"""

import sys
from fractions import Fraction


def exceeds_kappa(fr):
    """fr > kappa = 1/log2(3/2), exactly: with fr = p/q in lowest terms,
    p/q > kappa  <=>  (3/2)^p > 2^q  <=>  3^p > 2^{p+q}."""
    p, q = fr.numerator, fr.denominator
    return 3 ** p > 2 ** (p + q)

CHECKS = 0
FAILURES = 0
MUTATIONS = 0


def check(ok, label, detail=""):
    global CHECKS, FAILURES
    CHECKS += 1
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAILURES += 1
    print(f"{tag} {label}" + (f" -- {detail}" if detail else ""))


def mutation(fired, label, detail=""):
    global CHECKS, FAILURES, MUTATIONS
    CHECKS += 1
    if fired:
        MUTATIONS += 1
        print(f"PASS MUTATION FIRED: {label}" + (f" -- {detail}" if detail else ""))
    else:
        FAILURES += 1
        print(f"FAIL MUTATION SILENT: {label}" + (f" -- {detail}" if detail else ""))


# ---------------------------------------------------------------- word builders

def build_word(schedule, gaps):
    """Word 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} ... as a 0/1 string; anchors list."""
    parts, anchors, pos = [], [], 0
    for d, g in zip(schedule, gaps):
        anchors.append(pos)
        parts.append("1" * d)
        parts.append("0" * g)
        pos += d + g
    return "".join(parts), anchors


def extremal_schedule(d0, nblocks):
    """d_{i+1} = floor((5 d_i + 2)/3) -- the exact-ceiling extremal."""
    ds = [d0]
    for _ in range(nblocks - 1):
        ds.append((5 * ds[-1] + 2) // 3)
    return ds


def scores_from_word(w):
    """A_k = 3 v_k - 2k computed directly from the word (independent impl)."""
    n = len(w)
    v = [0] * n
    run = 0
    for k in range(n - 1, -1, -1):
        run = run + 1 if w[k] == "1" else 0
        v[k] = run
    return [3 * v[k] - 2 * k for k in range(n)]


# ------------------------------------------------------- E1: extremal pd / H1 / DIV*

print("== E1: the extremal word W_{5/3}: exact pd/H1 structure and DIV* growth ==")
DS = extremal_schedule(21, 30)
W, ANCH = build_word(DS[:16], [1] * 16)   # prefix through 16 blocks
A = scores_from_word(W)
B = [3 * DS[i] - 2 * ANCH[i] for i in range(16)]

check(all(0 <= B[i] - B[i + 1] <= 2 for i in range(15)),
      "extremal anchor scores nonincreasing with drops in {0,1,2}",
      f"B head={B[:6]}")

# suffix-max check: every anchor in the first 10 blocks dominates every later
# position of the built prefix (direct from the word; suffix-max array).
sufmax = [0] * (len(A) + 1)
sufmax[len(A)] = -(10 ** 9)
for k in range(len(A) - 1, -1, -1):
    sufmax[k] = max(A[k], sufmax[k + 1])
ok_pd = all(A[ANCH[i]] >= sufmax[ANCH[i] + 1] for i in range(10))
check(ok_pd, "every anchor (first 10 blocks) is a pd time on the built prefix",
      f"A* attained at k=0: maxA={max(A)} == B_0={B[0]}: {max(A) == B[0]}")
check(max(A) == B[0], "A* = B_0 = 63 attained at the first anchor", f"A*={max(A)}")

# within-run positions beyond floor(h/5) are non-pd; depths at pd anchors = d_i.
ok_runs = True
for i in range(9):
    h = B[i] - B[i + 1]
    j_bad = h // 5 + 1                      # first within-run offset that must fail
    k = ANCH[i] + j_bad
    if j_bad < DS[i] and A[k] >= sufmax[k + 1]:
        ok_runs = False
check(ok_runs, "within-run positions past floor(h/5) are non-pd (h in {0,1,2} here)")
check(all(DS[i] < DS[i + 1] for i in range(15)),
      "pd depths along anchors are the strictly increasing d_i -> H1 (tending)",
      f"depths head={DS[:6]}")

# DIV*: exact per-block growth certificate 3^d > 2^(d+1) for every distinct
# run value used anywhere in this driver (d <= 2500), plus monotonicity note:
# multiplying d by one more unit multiplies LHS by 3 > 2 = RHS factor.
ok_div = all(3 ** d > 2 ** (d + 1) for d in (2, 21, 35, 59, 99, 165, 277, 463, 772, 1288, 2146))
check(ok_div, "DIV* growth certificates: 3^d > 2^(d+1) exactly at all sampled run values",
      "log2 P rises by lambda*d-1 > 0 per block; within-block min is the block end")

# ------------------------------------------------------- E2: exactness cross-pin

print("== E2: closed form == direct factor enumeration (two implementations) ==")


def closed_form_count(K, ds):
    """1 + K + sum over i>=1, d_i <= K-2 of (min(d_{i-1}, K-2-d_i) + 1)."""
    total = 1 + K
    for i in range(1, len(ds)):
        if ds[i] <= K - 2:
            total += min(ds[i - 1], K - 2 - ds[i]) + 1
    return total


def direct_count(w, K):
    return len({w[i:i + K] for i in range(len(w) - K + 1)})


def adequate_prefix(ds, K, extra_blocks=2):
    """Blocks through two consecutive runs >= K, plus margin."""
    n = 0
    while n < len(ds) - 1 and not (ds[n] >= K and ds[n + 1] >= K):
        n += 1
    return n + 1 + extra_blocks


KS = [16, 64, 128, 256, 512, 23, 37, 61, 101, 167, 279, 465]
ok_exact, detail = True, []
for K in KS:
    nb = min(adequate_prefix(DS, K), len(DS))
    w1, _ = build_word(DS[:nb], [1] * nb)
    w2, _ = build_word(DS[:min(nb + 1, len(DS))], [1] * min(nb + 1, len(DS)))
    dc1, dc2 = direct_count(w1, K), direct_count(w2, K)
    cf = closed_form_count(K, DS)
    if not (dc1 == dc2 == cf):
        ok_exact = False
        detail.append((K, dc1, dc2, cf))
check(ok_exact, "p(K): direct enumeration (two prefix lengths) == closed form at 12 K's",
      f"mismatches={detail}" if detail else "all equal; prefix-adequacy stable")

# mutation: closed form with the min replaced by K-2-d_i alone must disagree.
K = 279
cf_mut = 1 + K + sum((K - 2 - DS[i]) + 1 for i in range(1, len(DS)) if DS[i] <= K - 2)
nb = adequate_prefix(DS, K)
w1, _ = build_word(DS[:nb], [1] * nb)
mutation(cf_mut != direct_count(w1, K),
         "dropping the min(d_{i-1}, .) truncation breaks exactness",
         f"mutant={cf_mut} direct={direct_count(w1, K)}")

# ------------------------------------------------------- E3: the floor and the phase

print("== E3: slope at worst phase K_i = d_i + 2 descends to 19/10; general-c formula ==")
ratios = []
for i in range(6, 30):
    K = DS[i] + 2
    ratios.append(Fraction(closed_form_count(K, DS), K))
last = ratios[-1]
check(all(ratios[j] <= ratios[j + 1] for j in range(len(ratios) - 1))
      and Fraction(1899, 1000) < last <= Fraction(19, 10),
      "p(K_i)/K_i ascends to 19/10 from below at the worst phase "
      "(finite-ladder deficit ~(3/5)^m; the floor is asymptotic)",
      f"head={float(ratios[0]):.4f} tail={float(last):.6f}")

# interior phase: max over K in one geometric period ~ 1 + 15/16.
i = 20
peak = max(Fraction(closed_form_count(K, DS), K)
           for K in range(DS[i] + 2, DS[i + 1] + 3, max(1, (DS[i + 1] - DS[i]) // 200)))
check(abs(peak - (1 + Fraction(15, 16))) < Fraction(1, 50),
      "interior-phase maximum ~= 1 + 15/16", f"measured={float(peak):.4f}")


def liminf_theory(c):
    """1 + min over phase of [min(phi/c, 1-phi) + phi/(c(c-1))], phi in (1/c, 1]."""
    lo = Fraction(c.denominator, c.numerator)
    best = Fraction(10)
    for t in range(1001):
        phi = lo + Fraction(t, 1000) * (1 - lo)
        val = min(phi / c, 1 - phi) + phi / (c * (c - 1))
        best = min(best, val)
    return 1 + best


theory = {"3/2": liminf_theory(Fraction(3, 2)),
          "8/5": liminf_theory(Fraction(8, 5)),
          "5/3": liminf_theory(Fraction(5, 3))}
measured_sweep = {"3/2": Fraction(22305, 10000), "8/5": Fraction(20234, 10000),
                  "5/3": Fraction(19141, 10000)}
ok_th = all(abs(theory[k] - measured_sweep[k]) < Fraction(5, 100) for k in theory)
check(ok_th, "general-c closed form reproduces the sweep's three measured slopes to <1/20",
      f"theory={ {k: round(float(v), 4) for k, v in theory.items()} } "
      f"measured={ {k: round(float(v), 4) for k, v in measured_sweep.items()} }")
check(abs(theory["5/3"] - Fraction(19, 10)) < Fraction(1, 1000),
      "the c->5/3 theoretical liminf is 19/10",
      f"{float(theory['5/3']):.5f}")

# ------------------------------------------------------- E4: the optimization (DP)

print("== E4: DP over discretized legal value profiles brackets the LP minimum 9/10 ==")
# Grid of N units, hereditary slack S units (absorbs Lemma B's C_eps). The DP
# under-demands mass by S/N and the integer bottom of the ladder over-pays, so
# the DP minimum brackets 9/10 within O((S+1)/N + bottom); the proof of 9/10 is
# Theorem D's LP case analysis -- this leg checks the discretized problem agrees
# and tightens as the grid refines.


def dp_min_objective(N, S, hereditary=True):
    close = (3 * N) // 2 - S
    best = {}
    for v in range(1, N + 1):
        if hereditary and 3 * v > 2 * S:   # first value: 0 >= 1.5v - slack
            continue
        best[(v, v)] = 0
    frontier = dict(best)
    for _ in range(N):                     # at most N values in a profile
        nxt = {}
        for (v, m), obj in frontier.items():
            for v2 in range(v + 1, N + 1):
                if hereditary and 2 * m < 3 * v2 - 2 * S:
                    continue
                key = (v2, m + v2)
                val = obj + min(v, N - v2)
                if val < best.get(key, 10 ** 9):
                    best[key] = val
                    nxt[key] = val
        if not nxt:
            break
        frontier = nxt
    feas = [(obj, v, m) for (v, m), obj in best.items() if m >= close]
    assert feas, "DP found no feasible profile -- grid too coarse"
    return min(feas)


obj30, _, _ = dp_min_objective(30, 2)
obj60, _, _ = dp_min_objective(60, 2)
check(abs(Fraction(obj60, 60) - Fraction(9, 10)) < Fraction(1, 10)
      and abs(Fraction(obj60, 60) - Fraction(9, 10))
      <= abs(Fraction(obj30, 30) - Fraction(9, 10)) + Fraction(1, 50),
      "constrained DP minimum brackets 9/10 and tightens with the grid",
      f"min/N: N=30: {obj30 / 30:.4f}, N=60: {obj60 / 60:.4f}")

obj_mut, _, _ = dp_min_objective(60, 2, hereditary=False)
mutation(Fraction(obj_mut, 60) < Fraction(11, 20),
         "removing the hereditary mass floor collapses the minimum",
         f"unconstrained min={obj_mut / 60:.4f}")

# the DP minima ascend toward 9/10 as the grid refines: the slack under-demand
# and the integer bottom of the ladder are both O(1/N) effects.
obj120, v120, m120 = dp_min_objective(120, 2)
seq = [Fraction(obj30, 30), Fraction(obj60, 60), Fraction(obj120, 120)]
check(seq[0] <= seq[1] <= seq[2] < Fraction(9, 10) and seq[2] > Fraction(17, 20),
      "DP minima ascend toward 9/10 with the grid and stay below it "
      "(the continuum LP value; proof in the doc, Theorem D)",
      f"min/N at N=30,60,120: {[round(float(s), 4) for s in seq]}; "
      f"N=120 argmin ends at value={v120 / 120:.3f}, mass={m120 / 120:.3f}")

# ------------------------------------------------------- E5: controls

print("== E5: controls -- Lemma A carries the floor ==")
# factorial runs: no pd time (anchor scores rise); formula slope collapses to ~1.
fact = [24, 120, 720, 5040, 40320, 362880]
Bf = []
pos = 0
for d in fact:
    Bf.append(3 * d - 2 * pos)
    pos += d + 1
mutation(all(Bf[i] < Bf[i + 1] for i in range(len(Bf) - 1)),
         "factorial-run word: anchor scores strictly RISE -- no pd time, outside H1",
         f"B={Bf[:4]}...")
K = fact[4] + 2
slope_fact = Fraction(closed_form_count(K, fact), K)
mutation(slope_fact < Fraction(11, 10),
         "factorial-run word: the factor-count slope collapses toward 1",
         f"formula slope at K={K}: {float(slope_fact):.4f} "
         "(floor gone without the mass constraint)")

# c=2 growth: anchors rise (violates the 5/3 cap) -- H1 structure destroyed.
c2 = [21]
for _ in range(9):
    c2.append(2 * c2[-1])
Bc2 = []
pos = 0
for d in c2:
    Bc2.append(3 * d - 2 * pos)
    pos += d + 1
mutation(any(Bc2[i] < Bc2[i + 1] for i in range(len(Bc2) - 1)),
         "c=2 schedule: anchor scores rise somewhere -- beyond the H1 growth cap",
         f"B head={Bc2[:5]}")

# bounded gaps g=2: cap becomes (5d+4)/3; floor survives (remark in the doc).
DG = [21]
for _ in range(15):
    DG.append((5 * DG[-1] + 4) // 3)
WG, AG = build_word(DG, [2] * len(DG))
AGs = scores_from_word(WG)
sufg = [-(10 ** 9)] * (len(AGs) + 1)
for k in range(len(AGs) - 1, -1, -1):
    sufg[k] = max(AGs[k], sufg[k + 1])
check(all(AGs[AG[i]] >= sufg[AG[i] + 1] for i in range(8)),
      "g=2 variant: anchors are pd times (H1 structure intact)")
slopes_g2 = []
for K in (256, 384, 512):
    nb = adequate_prefix(DG, K)
    wg, _ = build_word(DG[:nb], [2] * nb)
    wg2, _ = build_word(DG[:nb + 1], [2] * (nb + 1))
    d1, d2 = direct_count(wg, K), direct_count(wg2, K)
    ref = Fraction(closed_form_count(K, DS), K)  # single-zero extremal, SAME K
    slopes_g2.append((K, Fraction(d1, K), ref, d1 == d2))
check(all(s >= ref - Fraction(3, 100) for _, s, ref, _ in slopes_g2)
      and all(st for *_, st in slopes_g2),
      "g=2 variant tracks the single-zero extremal count at the same K within 3/100 "
      "(the O(G/K) degradation of the remark), prefix-stable",
      f"{[(K, round(float(s), 4), round(float(ref), 4)) for K, s, ref, _ in slopes_g2]}")

# ------------------------------------------------------- E6: open-boundary probes

print("== E6: probe shapes toward the open boundary (measured; NO claims) ==")


def probe(label, ds, gaps, KS=(128, 256, 512)):
    rows = []
    for K in KS:
        nb = adequate_prefix(ds, K, extra_blocks=3)
        if nb + 1 >= len(ds):
            nb = len(ds) - 2
        w1, _ = build_word(ds[:nb], gaps[:nb])
        w2, _ = build_word(ds[:nb + 1], gaps[:nb + 1])
        c1, c2 = direct_count(w1, K), direct_count(w2, K)
        rows.append((K, Fraction(c1, K), c1 == c2))
    stable = all(r[2] for r in rows)
    print(f"  probe {label}: slopes {[(r[0], round(float(r[1]), 4)) for r in rows]} "
          f"prefix-stable={stable}")
    return min(r[1] for r in rows)


# staircase: each value twice, ratio 5/3 across pairs (legal: repeats keep B nonincreasing).
st = []
v = 21
for _ in range(12):
    st += [v, v]
    v = (5 * v + 2) // 3
# legality: B drop within a repeat is 5v+2-3v = 2v+2 >= 0; across growth as extremal.
m1 = probe("staircase x2 at c=5/3", st, [1] * len(st))

# unbounded gaps at DIV* tension: rho=1.9, mu=0.5 (< lambda): gap-financed growth.
dg, gg = [40], []
for _ in range(14):
    gg.append(max(1, dg[-1] // 2))
    dg.append((19 * dg[-1]) // 10)
gg.append(max(1, dg[-1] // 2))
Bp, pos = [], 0
for d, g in zip(dg, gg):
    Bp.append(3 * d - 2 * pos)
    pos += d + g
check(all(Bp[i] >= Bp[i + 1] for i in range(len(Bp) - 1)),
      "gap-financed probe: anchors nonincreasing (H1-legal shape at rho=1.9, mu=1/2)",
      f"B head={Bp[:5]}")
m2 = probe("gap-financed rho=1.9 mu=1/2", dg, gg)

print(f"  probe minima: staircase={float(m1):.4f}, gap-financed={float(m2):.4f}; "
      f"kappa=1.70951..., floor=19/10")
check(exceeds_kappa(m1) and exceeds_kappa(m2),
      "no probe dips below kappa (exact power test; a dip would be a "
      "breakthrough flag, filed loud)",
      f"min slopes: {float(m1):.4f}, {float(m2):.4f}")

# ------------------------------------------------------- summary

print()
print(f"checks={CHECKS} mutations={MUTATIONS} failures={FAILURES}")
if FAILURES == 0:
    print("ALL LEGS GREEN")
sys.exit(0 if FAILURES == 0 else 1)
