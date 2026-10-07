---
name: research/models_computation/denominator_realization_l108/doors/boundary_strip_structure
desc: |
  Dormant door: characterize the boundary strip (j < s or a < t)
  exactly. The claim carves it out — the strip contributes at most
  finitely many extra residues per M, computable per instance, with
  no rigidity and no pumping (a class can be met exactly once
  there). A closed-form description of the strip residues and of
  which classes are strip-only would sharpen (ii)/(iii) into a
  statement about ALL valid pairs; no consumer needs it.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:09:24Z
---

# research/models_computation/denominator_realization_l108/doors/boundary_strip_structure

[[research/models_computation/denominator_realization_l108/doors/_index|..]]

***

**Dormant** (nothing is wrong; nobody has pushed).

**The approach.** The claim quantifies past the floors j >= s,
a >= t, and everything below is a strip of bounded width (j < s or
a < t, infinite as a set of pairs) left to per-instance work: the
evidence does not enumerate its residues, but keeps two live
witnesses there (purity break at M = 3 along the period
(alpha, beta) = (1, 0) from (a, j) = (0, 2); the class 0 met exactly
once by the family with base (a, j) = (0, 2), period (1, 2) at
M = 3), which show that neither rigidity nor pumping extends there.
What is NOT done is a closed-form description: which residues are
strip-only for a given M, how the strip count grows in (s, t), and
whether a uniform statement about all valid pairs (strip included)
can be recovered by replacing "infinitely often" with an explicit
finite-exceptions bound keyed on s + t.

**Why dormant.** No consumer reads the strip: the realization
consumers apply (iii-c) to Lambda*, the past-floor valid points of
a family, which excludes the strip by definition (a family can keep
infinitely many points below the floors, e.g. along a period with
alpha = 0 from a base with a < t), and the coverage leg (iv-c)
restricts to a >= max(s, t) explicitly. The door opens if a
consumer ever needs uniform statements over ALL valid pairs — for
instance a certificate-family audit that counts small denominators
exactly — at which point the strip becomes the whole content.
