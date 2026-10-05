---
name: research/g2_divergence/div/run_count_law_kernel_l348/doors/cutpoint_congruence_weld
desc: |
  Open door: formalize the CORRECTED cut-point congruence
  v_2(y 3^nu - n) = S_{nu-1} + v_2(3 x_{nu-1} + 1) -- exactly S_nu
  for nu <= m-1, only >= S_nu at the seam nu = m (the form claimed
  exact at every truncation was refuted at the seam;
  counterexamples at j = 6 and j = 11). Payoff: the weld kernel on
  both
  sides (existence and measure-neutrality); reduced by the source
  program's closure of the hover channel.
tags: []
sources: []
status: open
created: 2026-07-24T01:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/run_count_law_kernel_l348/doors/cutpoint_congruence_weld

[[research/g2_divergence/div/run_count_law_kernel_l348/doors/_index|..]]

***

Status: **open**.

The earlier record recorded, alongside this claim, a cut-point
congruence coupling pinned dwell candidates to their own arc
endpoints: for a dwell chain with partial letter sums S_nu and
points x_nu, the 2-adic weld v_2(y 3^nu - n) was claimed EXACTLY
S_nu at every truncation nu. That exact form is REFUTED: equality
is genuinely forced for nu <= m-1 (a real exact 2-adic weld,
re-derivable from the telescoped affine chain identity), but at the
seam nu = m the law degrades to >= with coin-flip excesses --
counterexamples exist at j = 6 and j = 11, and the original
sample's two seam cases were both coincidentally exact. The
corrected law of record is v_2(y 3^nu - n) = S_{nu-1} +
v_2(3 x_{nu-1} + 1): equal to S_nu exactly for nu <= m-1, >= S_nu
at nu = m. Only the corrected form is a formalization target.

The door: formalize the corrected congruence (telescoped affine
chain identity plus a gamma-wipe base case; one induction over the
exact-step lemma), making the coupling statement kernel on both
sides -- the existence of the exact weld AND its measure-neutrality
(the u-lattice step is pinned into (1/2, 2) by the balance band of
this claim's part (b), so the weld is measure-neutral as a theorem,
not as a sign-blind independence assumption; the corrected measure
matched the naive one to four digits in the source measurement).

Honest payoff note: the hover channel this weld would calibrate was
closed by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]; the
door's remaining value is coupling-channel understanding and
sharpening, not a live kill route.
