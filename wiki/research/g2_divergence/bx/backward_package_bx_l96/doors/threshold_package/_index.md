---
name: research/g2_divergence/bx/backward_package_bx_l96/doors/threshold_package
desc: |
  Dormant door: the threshold-form package BX_R0(eps, K) -- BX3's
  existence-iff imposed only above a size threshold R0 -- which is
  what j = 1 members with b >= 5, 3 not dividing b, and j >= 2
  members whose offsets are all congruent to one eps mod 3^K
  satisfy (R0 = (b+3)/2, resp. max over offsets), together with the
  open other half of the mixing question: whether any exotic
  labeling rescues offset-class-mixed j >= 2 members at level 1.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:55:00Z
updated: 2026-10-07T22:31:27Z
---

# research/g2_divergence/bx/backward_package_bx_l96/doors/threshold_package

[[research/g2_divergence/bx/backward_package_bx_l96/doors/_index|..]]

***

**Status: dormant** (nothing wrong; nobody has pushed).

**The program.** The package as shipped fixes BX3's existence-iff with
threshold 0, which Theorem M+ shows is exactly the b = +-1 calibration.
Two named extensions sit one definition away:

- **The threshold package.** Define BX_R0(eps, K) by weakening BX3 to:
  for x with s(x) >= R0, the odd preimage exists iff
  lambda_1(x) = 2 eps (mod 3), and is unique; below R0 no constraint.
  Theorem M+(a)-(c) already proves every j = 1 member with 3 not
  dividing b satisfies BX_R0 with R0 = (b + 3)/2 (vacuous for
  b = +-1), and M+(e)'s converse proves
  the same for j >= 2 members whose offsets are all congruent to one
  eps mod 3^K (R0 = max over offsets of (b(r) + 3)/2). Undeveloped:
  which of the package's consequences survive the threshold -- the
  difference-inequality system of Theorem D should hold verbatim above
  R0-dependent size cutoffs, and the
  [[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]]-style floor
  engine should then run with constants degraded by R0, but nobody
  has written either down.
- **The mixing question, other half.** Lemma C's refutation is
  labeling-independent; the j >= 2 mixing example is not -- it refutes
  the natural labels n mod 3^k, and BX2's rigidity strongly suggests
  no labeling exists for offset-class-mixed members, but no proof is
  recorded. A resolution either way sharpens the compliance boundary
  of the package: refutation would upgrade the "can fail" clause to a
  clean dichotomy (unmixed iff threshold-BX), while a rescue would
  exhibit genuinely non-arithmetic labels on an arithmetic member.

**Why dormant.** The two mission maps have threshold 0, so nothing in
the package's consumers (the floor engine, the ancestry structure, the
interlock family) needs R0 > 0; the door matters only if the class of
compliant members itself becomes the object of study -- e.g. a
completeness question for the compliance table, or a b >= 5 member
needed as a witness elsewhere.
