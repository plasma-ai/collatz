---
name: research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening
desc: |
  Open door: the continuity-lemma strengthening -- prove that the
  infimum of osc(E[f_h]) over the slope-faithful deformation family
  is exactly 0. Stated on the claim page and never claimed; the
  kill theorem needs only one certified point below the floor.
tags: []
sources: []
status: open
created: 2026-07-23T22:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/smooth_flow/stage2_annihilation_test_l178/doors/continuity_lemma_strengthening

[[research/wall/smooth_flow/stage2_annihilation_test_l178/doors/_index|..]]

***

**The problem.** Prove that inf over entire h of osc(E[f_h]) = 0,
where f_h = f_C + h sin^2(pi x) ranges over the slope-faithful
deformation class with certified preconditions (f_h' > 0 on
[-1, 0], f_h > id inside).

**Why it is plausible.** The exact annihilator of the proof
(_proof.md): h_target = (f_flow - f_C)/sin^2(pi x) is an analytic
profile with f_C + h_target sin^2(pi x) = f_flow, whose modulus is
exactly 0, and the Chebyshev truncations f_hJ of h_target have
float moduli decaying geometrically in the degree J (about 7.5e-8
at J = 2 down to about 2.4e-24 at J = 32) -- every positive
threshold falls in float. What is missing is a proof that
osc(E[.]) is continuous on the family in a topology in which
h_J -> h_target, which together with osc(E[f_flow]) = 0 would give
inf = 0 (indeed lim along the ladder = 0). Alternatively, a
certified-per-rung ladder (a kill certificate at a sequence of J
with bounds -> 0) would give inf = 0 without any continuity lemma,
at the price of one adaptive-cover certificate per rung with
tolerance shrinking alongside the target.

**What it would buy.** Sharpening of the family verdict from "the
modulus is deformable below the certified floor" to "the modulus
is deformable to arbitrarily small size": the annihilability
reading of the kill (interpolation decoration, not integer-data
content) in its cleanest limit form. Nothing in the family
consumes the strengthening: the kill criterion is decided by the
one certified point of the claim page.

**Status note.** Open. The obstruction is genuinely analytic
(uniform control of the Koenigs linearizers along a deforming
family, e.g. joint continuity of (h, x) -> E_h(x) on a compact
sub-family in a norm controlling the certified preconditions), not
arithmetic; no integer-data content rides on it either way -- the
door is about the sharpness of a closure verdict, not about
reopening the family.
