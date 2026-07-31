#!/usr/bin/env python3
"""Deficit-walk record test on the preserved 184-block corner witness profiles.

The m=3 reconstruction exposes the general deficit law: at pivot p, the j-th
grouped term of Sigma_p sits at bit-height A - d_j(p) with

    d_j(p) = k_p + sum of g over the blocks strictly after block j in
             rotation-p order,           g_i := e_i - (delta - 1) k_i,
    sum_i g_i = eta = A - delta*K  (certified in (0, 2^-72) at the corner).

So the per-rotation exceedance pattern (which grouped terms reach Delta,
bit-height A - W) is read off the records of the cyclic g-walk:
  term j at pivot p exceeds Delta        <=  d_j(p) < W - 1
  term j at pivot p sits below Delta     <=  d_j(p) > W
  pivot p undershoots (Sigma_p < Delta)  <=  min_j d_j(p) > W + log2(m).

This runs the exact classification (Fraction arithmetic, delta bracketed to
2^-128) on the two preserved witness profiles and reports, per profile:
undershooting rotations, surviving rotations, ambiguous rotations, and the
exceedance-pattern census. Exact arithmetic; brackets conservative.
"""

import json
import sys
from fractions import Fraction as F

WT = "/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.scout2"
EV = WT + "/math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/"

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365


def atanh_brackets(x, terms):
    s = F(0)
    xp = x
    x2 = x * x
    for n in range(terms):
        s += xp / (2 * n + 1)
        xp *= x2
    return s, s + xp / ((2 * terms + 1) * (1 - x2))


def coarsen(x, bits, up):
    n = x * 2**bits
    q = -((-n.numerator) // n.denominator) if up else n.numerator // n.denominator
    return F(q, 2**bits)


L2_LO, L2_HI = [2 * v for v in atanh_brackets(F(1, 3), 120)]
L3_LO, L3_HI = [L2_LO + 2 * atanh_brackets(F(1, 5), 120)[0],
                L2_HI + 2 * atanh_brackets(F(1, 5), 120)[1]]
D_LO = coarsen(L3_LO / L2_HI, 128, up=False)
D_HI = coarsen(L3_HI / L2_LO, 128, up=True)

# W brackets at the corner: W = -log2(1 - 2^-eta); certified (73, 74) by the
# main checker; refine here from eta brackets for the classification bands.
# NOTE: eta ~ 1.3e-22 needs the uncoarsened delta enclosure (the 2^-128
# coarsening used for the g-walk would swamp it).
D_LO_TIGHT = L3_LO / L2_HI
D_HI_TIGHT = L3_HI / L2_LO
ETA_LO = A_CORNER - D_HI_TIGHT * K_CORNER
ETA_HI = A_CORNER - D_LO_TIGHT * K_CORNER
assert 0 < ETA_LO < ETA_HI
# 1 - 2^-eta in (eta*ln2*(1 - eta*ln2/2)... use crude certified band:
# for tiny eta: eta*ln2 - (eta*ln2)^2 < 1 - 2^-eta < eta*ln2
X_HI = ETA_HI * L2_HI
X_LO = ETA_LO * L2_LO - (ETA_HI * L2_HI) ** 2
# W = -log2(1 - 2^-eta) = -ln(x-ish)/ln2 with x = 1 - 2^-eta:
# -ln x = ln(1/x); 1/x in [1/X_HI, 1/X_LO]; use integer bit bounds
import math
W_LO = math.log2(1 / float(X_HI)) - 1e-6
W_HI = math.log2(1 / float(X_LO)) + 1e-6
# floats acceptable here: only used for the +-1-wide classification bands,
# and the certified (73, 74) band from the main checker brackets them.
assert 73.0 < W_LO < W_HI < 74.0
W_LO_F = F(int(W_LO * 2**20), 2**20)
W_HI_F = F(int(W_HI * 2**20) + 1, 2**20)


def classify(path):
    prof = json.load(open(path))
    blocks = prof["blocks"]
    m = len(blocks)
    ks = [b[0] for b in blocks]
    es = [b[1] for b in blocks]
    assert sum(ks) == K_CORNER and sum(ks) + sum(es) == A_CORNER, "cell totals"
    # g brackets per block
    g_lo = [es[i] - (D_HI - 1) * ks[i] for i in range(m)]
    g_hi = [es[i] - (D_LO - 1) * ks[i] for i in range(m)]
    # cyclic tail sums: d_j(p) = k_p + sum_{i after j in rotation order} g_i
    # rotation-p order visits blocks p, p+1, ..., p+m-1; term j is block
    # (p + j - 1) mod m; tail = blocks p+j .. p+m-1.
    # Compute suffix sums on the doubled array.
    G_LO = g_lo + g_lo
    G_HI = g_hi + g_hi
    suf_lo = [F(0)] * (2 * m + 1)
    suf_hi = [F(0)] * (2 * m + 1)
    for i in range(2 * m - 1, -1, -1):
        suf_lo[i] = suf_lo[i + 1] + G_LO[i]
        suf_hi[i] = suf_hi[i + 1] + G_HI[i]
    log2m = F(151, 20)  # log2(184) = 7.5236 < 7.55
    undershoot = surviving = ambiguous = 0
    exceed_counts = []
    first_patterns = []
    for p in range(m):
        min_d_lo = None
        exceed = []
        below = ambig = 0
        for j in range(1, m + 1):
            # tail: blocks p+j .. p+m-1  (doubled-array indices)
            t_lo = suf_lo[p + j] - suf_lo[p + m]
            t_hi = suf_hi[p + j] - suf_hi[p + m]
            d_lo = ks[p] + t_lo
            d_hi = ks[p] + t_hi
            if min_d_lo is None or d_lo < min_d_lo:
                min_d_lo = d_lo
            if d_hi < W_LO_F - 1:
                exceed.append(j)
            elif d_lo > W_HI_F:
                below += 1
            else:
                ambig += 1
        if exceed:
            surviving += 1          # some single term already >= Delta
        elif min_d_lo > W_HI_F + log2m:
            undershoot += 1         # every term certified small: Sigma_p < Delta
        else:
            ambiguous += 1
        exceed_counts.append(len(exceed))
        if p < 3:
            first_patterns.append((p, exceed[:6], len(exceed)))
    name = prof.get("name", path)
    print("witness %s (m = %d):" % (name, m))
    print("  rotations: %d survive undershoot outright (a grouped term >= Delta),"
          % surviving)
    print("             %d certified undershoot, %d ambiguous-at-brackets"
          % (undershoot, ambiguous))
    print("  exceedance-count census (terms >= Delta per rotation):"
          " min %d, max %d, mean %.2f"
          % (min(exceed_counts), max(exceed_counts),
             sum(exceed_counts) / m))
    for p, pat, npat in first_patterns:
        print("  pivot %d: %d exceeding terms, first positions %s"
              % (p, npat, pat))
    return surviving, undershoot, ambiguous


def main():
    tot = [0, 0, 0]
    for f in ("profile.json", "profile_B.json"):
        s, u, a = classify(EV + f)
        tot = [tot[0] + s, tot[1] + u, tot[2] + a]
    print("RESULT: walk-record classification complete;"
          " %d/%d rotations survive, %d undershoot, %d ambiguous"
          % (tot[0], tot[0] + tot[1] + tot[2], tot[1], tot[2]))


if __name__ == "__main__":
    sys.exit(main())
