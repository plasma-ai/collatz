---
name: research/models_computation/affine_annotation_kill_l127/doors/boolean_threshold_representability
desc: |
  OPEN: with the class s granted as an input, is the BOOLEAN
  t = [N > s] representable per residue class of the word data?
  L127 kills affine forms for the VALUES s and N; the one-bit
  rebound indicator is not covered either way. Both values occur
  on structured infinite families (the class-1 spine rebounds at
  every level; the t = 0 bound gives non-rebound cofinally).
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/affine_annotation_kill_l127/doors/boolean_threshold_representability

[[research/models_computation/affine_annotation_kill_l127/doors/_index|..]]

***

**Open.**

[[theory/models_computation/L127_affine_annotation_kill/_index|L127]]
kills per-residue AFFINE representations of the annotation VALUES.
The residual question is one bit: granting s_p as an input, is the
boolean t = [N_p > s_p] — "does this class certify only above its
representative" — representable per residue class of
(j, a_p, val(p))? Nothing on the claim page decides this either
way. What is known: both values occur on structured infinite
families at b = +1 — the class-1 spine has t = 1 at every level
j >= 4 (N = 1 + 2^j), rebound classes exist off the spine (s = 7 at
j = 8, N = 263), and the t = 0 bound (m 2^{q-1} + m^2 <= 2^{j-1})
puts t = 0 on a cofinal family — while at b = -1 the boolean is
identically 0 off the all-zero word, so any positive representation
result must be sign-aware. A resolution in either direction would
sharpen the annotation wall: representable would isolate exactly
where the affine kill's information loss lives (the values, not the
comparison); non-representable would extend the kill to the
weakest useful annotation query.
