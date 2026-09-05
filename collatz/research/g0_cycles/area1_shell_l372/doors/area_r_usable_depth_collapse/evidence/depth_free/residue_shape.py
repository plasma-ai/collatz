#!/usr/bin/env python3
"""CONVERGE 2.9 NEW WORK (3): the sharp shape of the DE(b) residue.

(G) is consumed in `selector_theorem.md:378-381` only to give log2 q_j > m+1,
which makes the two (Gaps) strictly positive.  Under a low-digit run the ladder
growth rate decides whether that can fail:

    run of all 1s  -> rate phi   = 1.618... < 2   (G) eventually FAILS
    run of all 2s  -> rate 1+r2  = 2.414... > 2   (G) is free
    threshold rate 2: the exact object is the CONTINUANT (Perron root of
    the run's transfer product), not the digit average — the periodic word
    (2,2,1,2,1,2,1) averages 11/7 > 3/2 yet its Perron root 127.008 < 2^7
    fails (G) (2.10 witness, average_threshold_obstruction). One direction
    IS a theorem: average <= 3/2 always fails (G) (the norm bound,
    evidence/depth_free/norm_bound_check.py).

So the residue is not "no long {1,2}-run", and not an average threshold;
it is the demand-set/geometric-gap form (demand_set.md,
hr_geometric_gap.md). This script's MEASURED role on the certified digits
is unchanged; it reports the (G) margin actually achieved.
"""
from __future__ import annotations
import json
from fractions import Fraction as F

def ln_bounds(xn, xd, scale, terms):
    t = 0
    for k in range(terms):
        e = 2 * k + 1
        t += F(2 * scale * xn ** e, xd ** e * e)
    e = 2 * terms + 1
    return t, t + F(2 * scale * xn ** e, xd ** e * e) / (1 - F(xn ** 2, xd ** 2))

def certified_cf(n, sb=2400, st=900):
    s = 1 << sb
    l2lo, l2hi = ln_bounds(1, 3, s, st)
    a5lo, a5hi = ln_bounds(1, 5, s, st)
    lo, hi = (l2lo + a5lo) / l2hi, (l2hi + a5hi) / l2lo
    def eu(fr, c):
        nu, de, o = fr.numerator, fr.denominator, []
        for _ in range(c):
            a = nu // de; o.append(a); nu, de = de, nu - a * de
            if de == 0: break
        return o
    tl, th, out = eu(lo, n + 8), eu(hi, n + 8), []
    for x, y in zip(tl, th):
        if x != y: break
        out.append(x)
    return out[:n]

cf = certified_cf(120)
P, Q = [cf[0]], [1]
pm, qm = 1, 0
for a in cf[1:]:
    P.append(a * P[-1] + pm); Q.append(a * Q[-1] + qm); pm, qm = P[-2], Q[-2]

rep = {}
# runs of digits <= 2, with their averages
runs, cur = [], []
for i, a in enumerate(cf):
    if i == 0: continue
    if a <= 2: cur.append((i, a))
    else:
        if cur: runs.append(cur)
        cur = []
if cur: runs.append(cur)
rep["runs"] = [{"start": r[0][0], "len": len(r),
                "digits": [d for _, d in r],
                "avg": str(F(sum(d for _, d in r), len(r)))} for r in runs]
rep["longest_run_le_2"] = max(len(r) for r in runs)
sub = [r for r in runs if F(sum(d for _, d in r), len(r)) < F(3, 2)]
rep["runs_with_avg_below_3_2"] = [
    {"start": r[0][0], "len": len(r), "digits": [d for _, d in r],
     "avg": str(F(sum(d for _, d in r), len(r)))} for r in sub]
rep["longest_run_avg_below_3_2"] = max([len(r) for r in sub], default=0)
rep["longest_all_ones_run"] = max(
    (len(r) for r in runs if all(d == 1 for _, d in r)), default=0)

# (G) margin at the natural depth (last renewal position <= j-1)
mar = []
for j in range(8, len(cf) - 2):
    idx = [i for i in range(1, j) if cf[i] >= 3]
    if not idx: continue
    r = idx[-1] - 1
    if r < 3 or j < r + 2: continue
    m = j - r
    margin = Q[j].bit_length() - (m + 1)      # >= log2 q_j - (m+1)
    mar.append({"j": j, "r": r, "m": m, "G_margin_bits": margin,
                "G_holds": Q[j] > 2 ** (m + 1)})
rep["G_margin_min"] = min(x["G_margin_bits"] for x in mar)
rep["G_margin_min_at"] = [x for x in mar
                          if x["G_margin_bits"] == rep["G_margin_min"]]
rep["G_holds_everywhere_at_natural_depth"] = all(x["G_holds"] for x in mar)
rep["levels_measured"] = len(mar)
# growth-rate facts, exact: the all-1 and all-2 Pell/Fibonacci comparison
rep["growth_facts"] = {
    "all_ones_falls_behind_2_pow_m": [
        {"m": m, "F_m_plus_1": (lambda n: __import__('functools').reduce(
            lambda t, _: (t[1], t[0] + t[1]), range(n), (0, 1))[0])(m + 1),
         "two_pow_m": 2 ** m} for m in (5, 10, 20, 40)],
}
print(json.dumps(rep, indent=2, sort_keys=True))
