---
name: research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse
desc: |
  Open door on L270: prove the sharp G-collapse -- measured, the
  survivor count S_d(j) reaches the atom count N_d^{win} already by
  j ~ A + L, while the proved per-word cutoff only kills G by
  j ~ L + A log2 3. Closing the gap is an equidistribution theorem
  with power savings for the fixed-point family {x_d(V) mod 2^j} at the
  middle-range levels L < j < j*(A, L), where the collapse point A + L
  lies; no recorded input of the lane reaches it.
tags: []
sources: []
status: open
created: 2026-07-23T23:25:00Z
updated: 2026-10-07T22:34:07Z
---

# research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/_index|..]]

***

**The gap.** L270 (b)(ii) kills each near word's landings once
2^j > 3 |Delta(V)| 2^L, which in the worst case is
j ~ L + A log2 3 -- the j* territory. The measured behavior is far
sharper: S_d(j; A, L) collapses exactly to the atom count
N_d^{win}(A) by j <= A + L on 23 of the 24 swept (d, A) pairs
(A <= 12, L = 16, both signs; re-measured, labeled as data, in
`evidence/main.py`, full mode). The one straggler is
(d, A) = (-1, 6): the near word V = (1,1,1,1,0,1) holds the single
extra survivor y = 46865 to depth exactly 23, since
Delta(V) y - d C(V) = -179 * 46865 + 227 = -2^23 exactly, so
collapse lands at j = 24 = A + L + 2. (An earlier record of this
sweep claimed <= A + L on all 24 pairs; the witness refutes that
record, and the corrected data is what is pinned here.) The gap
between the proved cutoff and the observed one is about
A (log2 3 - 1) letters, and it is exactly the unproved content: the
heuristic G_d(j) ~ 2^{A+L-j} (each near word's landing class meets
the window with density 2^{-j}) predicts the observed collapse
point -- including the straggler, since an expected count
2^{A+L-j} < 1 permits an occasional survivor a couple of letters
past A + L -- and making it a theorem is a
discrepancy/equidistribution statement for the fixed-point family
{ x_d(V) mod 2^j : V in {0,1}^A } with power savings at the
middle-range levels L < j < j*(A, L) of
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]
(j*(A, L) ~ L + 1 + A log2 3), which contain the measured collapse
point j ~ A + L.

**Why the lane's recorded inputs cannot reach it.** The
within-stratum conductor of
[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_index|L439]]
gives injectivity of V |-> x_d(V) mod 2^t at level t = A - 1 and
says nothing at levels j > A, which is where the collapse lives.
The adelic-rigidity dichotomy P1 quoted as the external input on
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
decides cycle-or-void from a word's residue with a no-near-cycle
margin -- integrality margins, not landing counts at 2-power levels
beyond A. And any single-cell
certified enclosure is subsumed by the elementary ceiling j*
already proved. Genuinely new equidistribution input is required.

**Same territory, other viewpoints.** From the survivor-count side this is the
middle-range transient of
[[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|middle_range_decay]]
(that door asks for the decay rate, this one for the collapse threshold; one
theorem would close both). At the program level, this bound is the first named
revival condition of the dormant operator/Fredholm door
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|operator_fredholm_promotion]]:
it alone would license truncation control for a determinant build over the
realization zeta.

**Status: open.** No attempt on record beyond the measurements and
the heuristic; the needed statement is precise and checkable, so
the door is open, not dormant.
