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
  without enumeration; both routes are now priced on the page —
  route (i)'s exchange rate measured (L620), route (ii)'s
  crossing-language sector collapsed to a single interval-avoidance
  obligation for the moving-modulus tail target at the corner (the
  mcld_program page's fixed bar, open).
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-07-31T23:24:34Z
---

# g0_cycles/L369_corner_slice_2e58/doors/full_window

[[g0_cycles/L369_corner_slice_2e58/doors/_index|..]]

[[g0_cycles/L369_corner_slice_2e58/doors/full_window/two_crossing_band_kill|two_crossing_band_kill]]: Lead (worked instance, tier 0): an explicit forty-cylinder family in
every corner-cell band, excluded whole by one closed-form exact-integer
certificate consuming the second crossing, with zero members scanned.
Demonstrated at r = 20 (heights strictly inside (2^60, 2^62) above the
cell floor, above both L369's asserted 2^58 slice and the unasserted
2^60 rung): forty periodic classes kill exactly
171,492,287,507 / 537,027,836,109 first-order candidates, periodic
density exactly 327/1024. Superseded as a law by L620 but retained as
the door's calibration: it is 77.09% of the exact depth-2 kill.

***

**Status: open.**

**The prize.** By the m = 92 window theorems, a nontrivial 92-cycle
must have its minimum inside a single certified window at this cell
(L229), and raising the verified no-cycle floor to the closing price
X* (L230) excludes it outright. The slice exclusions of this claim
attack the same window from below: clearing the whole habitable
height — about 2^73.9 above the cell floor — would close m = 92
without any floor raise.

**The scale gap.** The first-order band population is
N_r = F/(2 * 3^(r+1)) + O(1), since b_r - b_(r+1) = F q^r (1-q) +
O(1); at r = 20 the law agrees with the certified count
537,027,836,109 to 6.4 * 10^-13 relative. Consequently the census
to height H above the floor grows as H^(log_(3/2) 3) = H^2.7095...,
with exact per-4x-rung constant 3^(log_(3/2) 4) = 4^(log_(3/2) 3)
= 42.7847... (L620); the certified ladder's own per-4x ratios
(45.04, 39.82, 45.98, 42.29) oscillate around it, so the "about
46x" reading is one ladder step rather than the constant. The scan
cost scales as the census; the census to the window top is of
order 5.6 * 10^20 candidates, and direct enumeration is out by a
factor of about 10^11 over the completed 2^58 record.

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
- *Depth-nu kill fraction.* The first-jump law's surviving fraction
  4/7 + 2.18 * 10^-6 is sigma_1 in L620's notation, and the ladder
  is exact where computed: sigma_2 = 0.157216648326406..., so
  consuming the second crossing kills 0.842783351673594... of a
  band's first-order candidates, and sigma_3 is bracketed exactly
  in [0.066220417180682, 0.066220417180685]. Any hand-built
  cylinder table at depth 2 is a proper sub-family of this — the
  40-cylinder 327/1024 family of the recorded worked instance
  ([[g0_cycles/L369_corner_slice_2e58/doors/full_window/two_crossing_band_kill|two_crossing_band_kill]])
  captures 77.09% of what the second crossing actually kills — so
  a route (ii) candidate must be checked against 1 - sigma_nu
  before it is credited with anything new. The certificate at
  bounded depth is exactly alpha_nu > 1: no per-row K - r threshold
  table is load-bearing (L620 (B)).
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
count toward surviving-class count; its exchange rate is now
measured, and it does not turn favourable. A depth-nu cylinder cut
leaves exactly the fraction sigma_nu of a band's first-order
candidates (L620) and must read about 4.39 nu bits of 2-adic
phase, while sigma_nu falls only about 2^(-c nu) with c in
[0.21, 0.47] on every available reading (0.2113 from the
large-deviation variational bound, 0.3362 from Monte Carlo over
nu = 17..20, 0.4724 from a rigorous but grid-depressed bucketed
DP); so at any common resolving modulus the surviving-class count
goes as 2^((4.39 - c) nu) with exponent in [3.92, 4.18] and grows
with depth in every reading. Concretely at r = 20 (population
2^38.97): the DP's node count first matches plain enumeration at
nu ~ 9.6, where the rigorous bound sigma_10 >= 2.481 * 10^-3 caps
the candidate-count reduction at 403x against the 10^11 this door
needs; even at twice that depth the cap is 11,077x, so no
bounded-depth cut of depth <= 20 comes within 7.0 orders of
magnitude. Closing the band outright needs
sigma <= 1.86 * 10^-12, i.e. depth nu >~ 147 at resolving modulus
~2^644, far past the band width 2^60, where every class holds at
most one member and the DP is enumeration. Depth buys density,
never frontier size; and because the killed density is
r-independent, an r-fixed-density cut never changes the census
growth exponent — the fixed-density pre-kill any route (ii)
candidate is checked against first. (Measurement: exact-arithmetic
Monte Carlo, N = 4 * 10^6, anchored on the exact sigma_1, sigma_2
of L620; the reduction caps are rigorous lower bounds on sigma_nu
from the monotone bucketing; the asymptotic rate itself is a
large-deviation computation, not a theorem.) Or (ii) a genuinely
new mechanism that excludes entire bands without per-candidate
scans, consuming the closure congruence x Delta = S(w) beyond its
first crossing. Route (ii)'s crossing-language sector is now
narrowed by theorem at the corner's own constants (the
corner_window door's
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/moving_cofactor_saturation_wall|moving_cofactor_saturation_wall]]
and
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/universal_crossing_collision|universal_crossing_collision]]
pages, tier 0): the moving first-crossing cofactor — the one
candidate modulus the carry-collapse fence does not pre-kill — is
formally saturated on every deep first-crossing stratum, every
finite same-tail collection below the saturation bar is walled
with it, and the whole rotated vector of moving-cofactor
congruences collapses to the single divisibility lcm_nu c_nu | D
of one scalar defect, so no method in this family buys independent
fibres. The surviving crossing-language obligation is the moving-conductor
decay program, now stated with a fixed bar on its own page
([[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/mcld_program|mcld_program]],
open): the completion-side multiplicity clause it used to carry is
false as posed (an occupied fibre forces C >= L/M, and the repair
by an order hypothesis fails on an explicit injective family), the
~1.5-1.9 bits-per-crossing margin was an instrument artifact (the
constant was measured as max over mean-on-support, which equals the
demanded max*L/M only on saturation), and above the exact threshold
r_2 = ceil((2A-K)/8) = 55775811604430667560 the completion count is
a 0/1 indicator: the whole obligation is one interval-avoidance
count for the moving-modulus tail target
t_x(r) = 2^(A-n_r) x - 3^(k_r) x_(n_r) mod L'_r(x), with the
start-side moment as its main term — and one empty band at r_2
kills every corner cycle with lambda < K/r_2 = 3.686763... A successor instrument must consume global closure or
minimum order through that lcm's growth, or in some genuinely
different way; for this sector the gap is no longer only scale.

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

**Program bar for route (ii) — the band-kill program (fixed at the
funding of its first priced work).** Route (ii) work passes this
door only as: (1) a minted claim proving, unconditionally at the
corner cell, a band-kill theorem — an explicitly characterized
family of congruence-size bands, each excluded whole by a
closed-form exact-integer certificate consuming the closure
congruence x·Δ = S(w) beyond its first crossing, evaluated on band
data alone with no per-candidate scan — with runnable
exact-arithmetic evidence at demonstration rungs and the excluded
first-order-census fraction stated exactly against this door's
recorded growth law; partial credit only as an exactly scoped
sub-family version with the obstruction to the rest named. And
(2) the program's cost curve stated with it: the certified
per-rung cost of the surviving residual after band kills, with the
crossover height (if any) where the residual re-enters enumeration
scale. No tier is self-asserted; claims enter the verify pool like
any survivor. A no-go product passes only as the route (ii) wall:
a proved obstruction with witness bands, closing the route and
re-pricing the door to route (i) alone.
