---
name: research/models_computation/truncated_spectral_ladder_l495/doors/close_the_sup
desc: |
  Dormant door: identify sup_E r_E. Along every ladder the rung
  roots increase strictly and stay below the rational envelope
  R(p,q), so the sup exists; L495 deliberately claims no limit or
  sup identity. Routes: prove sup_E r_E equals the untruncated
  periodic Perron value of the slope-p/q system, or exhibit a
  certified gap between the sup and R(p,q).
tags: []
sources: []
status: dormant
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/truncated_spectral_ladder_l495/doors/close_the_sup

[[research/models_computation/truncated_spectral_ladder_l495/doors/_index|..]]

***

**Dormant.** The ladder data are one-sided in the strongest
finite sense: r_E < r_{E'} strictly at every consecutive pair and
r_E < R(p,q) strictly at every rung, so sup_E r_E exists and lies in
(r_20, R(p,q)] for each listed convergent. What the claim
deliberately does not say is what the sup IS. The natural candidate
is the Perron value of the untruncated slope-p/q periodic system
(the infinite excess ladder driven by the same Beatty block), with
the compression domination of
[[theory/models_computation/L494_cf_spectral_family/_index|L494]] giving
r_E <= that value <= R(p,q) at every rung; but identifying the sup
with it needs a convergence argument for truncated Perron roots of
an infinite nonnegative operator, and no such argument is on the
record here.

Routes, in rough order of promise. First, monotone convergence with
an explicit tail bound: bound the defect between the E- and
(E+1)-rung roots by a certified geometric envelope in E (the mass
above excess E decays along the block; if the decay is certified,
the sup is pinned to any desired rational precision, which would
already upgrade the placement rows). Second, the untruncated
identification: realize the infinite periodic system as a weighted
shift with an explicit generating-function equation and show its
spectral radius is approached by the truncations from below.
Third, the negative route: exhibit a certified rational strictly
between sup_E r_E and R(p,q) (a persistent envelope gap uniform in
E), which would show the envelope is never attained and sharpen
L494's bracket. A worked rung table to any of these ends already
exists in this claim's evidence output.
