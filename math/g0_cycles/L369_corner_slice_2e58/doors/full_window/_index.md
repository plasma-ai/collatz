---
name: g0_cycles/L369_corner_slice_2e58/doors/full_window
desc: |
  Door (open): clear the corner cell's entire habitable window and
  close m = 92 outright. The window top sits about 2^74 above the
  cell floor and the first-order census to that height is order
  5.6 * 10^20 candidates, so rung-by-rung enumeration cannot reach
  it (cost scales as the census, about 46x per 4x-height rung);
  needs either the class-tree DP at scale with certified frontier
  accounting, or a new bottom-slice mechanism that kills whole bands
  without enumeration.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-07-23T18:05:00Z
---

# g0_cycles/L369_corner_slice_2e58/doors/full_window

[[g0_cycles/L369_corner_slice_2e58/doors/_index|..]]

***

**Status: open.**

**The prize.** By the m = 92 window theorems, a nontrivial 92-cycle
must have its minimum inside a single certified window at this cell
(L229), and raising the verified no-cycle floor to the closing price
X* (L230) excludes it outright. The slice exclusions of this claim
attack the same window from below: clearing the whole habitable
height — about 2^73.9 above the cell floor — would close m = 92
without any floor raise.

**The scale gap.** The first-order candidate census grows about
46x per 4x-height rung on the certified ladder, and the scan cost
scales as the census; the census to the window top is of order
5.6 * 10^20 candidates. Direct enumeration is out by a factor of
about 10^11 over the completed 2^58 record.

**The flicker structure of the residual.** The first-order
candidates carry exact structural laws — consequences of the
crossing-time identity
([[g0_cycles/L369_corner_slice_2e58/_proof|_proof]]) and short
congruence arithmetic — that any band-killing amplification must
consume, together with the refutation records of their tempting
sharper forms:

- *Flicker roots.* A single-'2' letter (the flicker step) fires at
  an odd y exactly when v_2(3y + 1) = 2, i.e. exactly when
  y == 1 mod 8 — one line of congruence arithmetic.
- *First-jump law.* For a band-r candidate (x == -1 mod 2^{r+1},
  eta < (2/3)^r) whose first crossing sits at s_1 = r + 1 + g
  (delay g >= 0), positivity of the crossing-time expansion forces
  2^{delta_1} - 1 < (3/2)^{g+1} on the first jump
  delta_1 = v_2(3^{s_1} u - 1), u = (x+1)/2^{s_1}. So delta_1 = 1
  is forced exactly for g <= 1: at g = 2 the bound (3/2)^3 = 3.375
  already admits delta_1 = 2, and explicit census candidates
  realize it — the sharper "forced for g <= 2" reading is false.
- *Cadence.* The only true cadence is the per-level envelope
  s_t >= log_{3/2}(2^{t-1}/eta), from the level-t crossing
  condition 2^{t-1} (2/3)^{s_t} <= eta; the sharper reading that
  consecutive crossings sit at least log_{3/2} 2 apart is false —
  zero gaps dominate the residual.
- *Kill fraction.* With dmax(g) = floor(log2(1 + (3/2)^{g+1})) the
  admissible first-jump count at delay g, the apparent pattern
  dmax(g) = floor(g/2) + 1 first fails at g = 11 (dmax = 7);
  consequently the geometric-limit fraction of first-order
  candidates surviving the first-jump law is 4/7 + 2.18 * 10^-6,
  not 4/7 — the "= 4/7 exactly" reading is refuted at the sixth
  digit.
- *Census precision.* The 5.63 * 10^20 first-order census to the
  window top is meaningful to its leading eight digits only: the
  window top enters as an eight-digit truncation of the
  closing-price ratio (the constant X* of L230, re-certified in
  exact arithmetic where consumed, L374), and longer census prints
  merely encode that truncation convention.

**Escape routes.** Either (i) the class-tree DP — the certificate
inequalities are monotone over letter cylinders, so whole classes
can be killed at internal nodes with an exact budget-cut/dip-cut/
per-integer accounting partition, which shifts cost from candidate
count toward surviving-class count; its behavior at heights far
above 2^58 is unmeasured — or (ii) a genuinely new mechanism that
excludes entire bands without per-candidate scans, e.g. an
amplification of the floor-adic pinch that consumes the closure
congruence x Delta = S(w) beyond its first crossing. Nothing known
walls either route; the gap is scale, not soundness.

**Program bar for route (i) — the census program (fixed; stated at
the funding of its first priced work).** Route (i) is the mechanism
of
[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/_index|the
return_time_census_path map]]; its funded work passes this door in
two planks, credited separately and only as follows:

1. **Word-faithfulness (gap r1; the soundness plank).** A minted
   claim proving the following. Put X_w = 8320000000000000000000 and
   J = 137528045312. For every odd x in the explicit corner window
   11235001691093021257303 <= x <= 17233559145553948757361 and every
   1 <= j < J, word ascent implies x_j > x unconditionally from
   rho_j > 0; if x_i > X_w for every 0 <= i < j, then integer
   descent at j equals word descent at j. Consequently the first
   integer-descent index equals the first word-descent index
   whenever either is below J, and for a hypothesized cycle minimum
   the above-floor frame holds at every proper prefix. At every such
   word-descent index, the claim carries runnable exact-arithmetic
   evidence for the certified NORMALIZED threshold envelope
   (mu_j/x) rho_j/(2^{c_j}-3^j) <= Theta* < 8.3185621513e21 < X_w,
   mu_j = min_{0<=i<j} x_i, through the strict horizon. Partial
   credit only as an exactly scoped sub-horizon or sub-window
   version of this framed statement, or of the unframed statement,
   with the obstruction to the rest named. No tier is asserted by
   the author; the claim enters the verify pool like any survivor.
2. **The class-level computation (gap r2; the scale plank).**
   Credited only against a validated port: first an
   interval-restricted run on a 2^30 sub-band of the window with
   exact soundness data reproduced (maximum descent threshold,
   budget ceiling bracket), then the measured full-window price
   re-quoted from the port before any at-scale commitment.
