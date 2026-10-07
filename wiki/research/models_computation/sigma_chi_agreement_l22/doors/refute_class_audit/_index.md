---
name: research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit
desc: |
  Walled door: the four-prong refutation program against the audit
  — re-enumerate everything from scratch and pin the total to the
  closed-form DP identity, recompute every margin hunting a
  nonpositive one, hunt a second tight point besides n = 1, and
  brute-force the statement on an initial segment. Walled by the
  certificate structure (Terras bijection completeness plus strict
  monotonicity); all four prongs come back clean.
tags: []
sources: []
status: walled
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T21:12:30Z
---

# research/models_computation/sigma_chi_agreement_l22/doors/refute_class_audit

[[research/models_computation/sigma_chi_agreement_l22/doors/_index|..]]

***

**Walled** (by the claim's own [_proof](../../../../../theory/models_computation/L22_sigma_chi_agreement/_proof.md),
steps 2 and 4: propagation is strict monotonicity of n d - rho in
n, and enumeration completeness is the Terras bijection — both
exact, leaving no gap for a probe).

**The attack design.** Refute the audit by finding a class it
missed or a margin it got wrong, in four prongs. (i) Re-enumerate
everything from scratch with an independent tree walk and pin the
result to an independent closed-form count: a missed or
double-counted class breaks the per-level identity
FD(j) = f_{j-1}(a_j) somewhere among the 19 dip levels. (ii)
Recompute every margin with exact integers and hunt any
nonpositive one besides the n = 1 class — a single ceil/floor or
rho-recurrence slip anywhere in 1,166,059 classes would surface.
(iii) Hunt tight points other than n = 1: any second margin-0
class falsifies "unique". (iv) Brute-force the statement itself by
whole-number scan (sigma vs chi computed independently along
orbits) on an initial segment through 2^20 (the claim's evidence;
the independent refutation review's own scan reached 2^24). A
fifth, softer target is the encoding itself: verify by independent
re-implementation that the enumeration covers exactly the first-dip
prefixes and that each margin is the least member exceeding 1
times d_p minus rho_p — an artifact whose encoding drifts from the
claim's quantifier would pass its own checks and still be wrong.

**Why it is walled.** All prongs come back clean and in exact
agreement: the enumeration total and every per-level count equal
the DP prediction, every margin is positive with the per-level
minima as recorded, the tight-point hunt returns exactly the class
of n = 1, and the scan agrees through its range. The reason is
structural: the certificate has only two load-bearing joints —
completeness (Step 4, the Terras bijection) and propagation
(Step 2, strict monotonicity) — and both are exact statements with
two-line proofs. The claim's evidence absorbs all four prongs as
permanent deterministic legs and keeps mutation probes (a
threshold shifted by one member, a dropped dip level) proving the
legs would catch a broken audit. Reopening this door requires an
error in one of the two joints — none is available.
