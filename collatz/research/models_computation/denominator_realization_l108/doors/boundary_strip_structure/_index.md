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
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/denominator_realization_l108/doors/boundary_strip_structure

[[research/models_computation/denominator_realization_l108/doors/_index|..]]

***

**Dormant** (nothing is wrong; nobody has pushed).

**The approach.** The claim quantifies past the floors j >= s,
a >= t, and everything below is a finite strip handled per
instance: the evidence enumerates its residues separately, and the
two live witnesses (purity break at M = 3 along (1, 0) from
(0, 2); the class 0 met exactly once by the family with base
(0, 2), period (1, 2) at M = 3) show that neither rigidity nor
pumping extends there. What is NOT done is a closed-form
description: which residues are strip-only for a given M, how the
strip count grows in (s, t), and whether a uniform statement about
all valid pairs (strip included) can be recovered by replacing
"infinitely often" with an explicit finite-exceptions bound keyed
on s + t.

**Why dormant.** No consumer reads the strip: the realization
consumers apply (iii-c) along infinite families, where all but
finitely many points are past the floors anyway, and the coverage
leg (iv-c) restricts to a >= max(s, t) explicitly. The door opens
if a consumer ever needs uniform statements over ALL valid pairs —
for instance a certificate-family audit that counts small
denominators exactly — at which point the strip becomes the whole
content.
