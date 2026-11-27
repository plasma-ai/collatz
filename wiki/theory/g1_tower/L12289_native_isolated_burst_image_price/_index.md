---
name: theory/g1_tower/L12289_native_isolated_burst_image_price
title: The joint five-image price at an isolated literal burst
desc: An exact complete-image lower bound and five explicit native representatives price an isolated even burst to within a constant factor, while a positive-source nonroot already has coefficient norm one.
tags: []
sources: []
id: L12289
statement: |
  Let s>=2 and A be a positive integer, F=1+A z^s+O(z^(4s)),
  n=2s+1 and N=4s. Impose the native degree caps and contact N,
  count the coefficient 1-norm of Q_1,...,Q_4, and retain the full
  original image (3^(2s)Q_0(2/3),...,3^(2s)Q_4(2/3)). If lambda_5
  is the least price at which these integral images span Q^5, then
  A/6<=lambda_5<=max(A+2,15). The lower bound permits all integral
  representatives and all image classes. Nevertheless Y-1-A z^s
  has coefficient price one and its original value at every positive
  integer C is nonzero. For s>=4, choose
  r=floor(s*log2(3/2)) and A=2(2^r-1). The prefix is realized by
  a positive integer shortcut orbit, its real sum through degree n-1
  is at most three, and lambda_5=2^((log2(3/2)/2)n+O(1)).
  On this family the coefficient-tail divisor exponent mu_n is N+3.
  Thus real prefix mass and this dyadic content alone do not give a
  source-uniform subexponential five-image price. No fixed-source
  cofinal assertion or obstruction to a single positive-source nonroot
  is claimed.
  More generally, if F=1+A z^s+O(z^t) with t>=2s+1, at the same
  n,N there are five independent complete original images with
  coefficient price at most max(15,3A+7), independent of the sizes
  of all coefficients in that later tail.
status: proved
tier: 0
depends_on: [L12288]
created: 2026-10-29T11:20:00Z
updated: 2026-10-29T11:47:28Z
---

# The joint five-image price at an isolated literal burst

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12289_native_isolated_burst_image_price/_proof|_proof]]: Two contact bands force integral Taylor coefficients to vanish below price A/6, and five explicit tuples give the matching upper bound without a fixed input-line restriction.

***

The [proof](_proof.md) controls every short integral contact tuple,
then gives five explicit independent complete images. No selected
input line or lattice basis supplies the lower bound.

**Standing.** Author-recorded proof, tier 0. The result separates the
cost of a five-image guard from the cost of a positive-source nonroot.
The latter can be much cheaper, even in the original native metric.

This extends the distinction exposed by the
[[theory/g1_tower/L12286_native_whole_image_correction_gap/_index|fixed whole-fiber obstruction]].
It is a finite-prefix family, not a divergent positive integer orbit.

## Roadmap

The family, both price bounds and the controlled-tail construction are
complete at author standing. General literal prefixes have preceding
blocks and earlier tail interactions; their complete fibers are not
reduced to this family.
