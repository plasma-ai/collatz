---
name: theory/g2_divergence/L807_principal_sum_zero_supply
title: Automatic short supply in a principal sum-zero space
desc: |
  L807: a principal whole sum-zero kernel has a primitive generator
  of weight at most 2^(r+3)(2r+1)^(5/2), without a supplied basis.
  Its shifts have height at most 2^(2r) for r>=16, and its generator
  cannot contain 243X-128. First-failure noncancellation stays open.
tags: []
sources: []
id: L807
statement: |
  Let r>=2, a_0,...,a_(3r) in {-1,1}, F=sum_(j=0)^(3r) a_j X^j,
  M[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r, and
  S0={q in Q[X]: deg q<=2r, Mq=0, q(1)=0}. Suppose M and
  [M;ones] have rational ranks r and r+1, and suppose
  S0=G Q[X]_(degree<=r-1), where G is primitive integral,
  G(0)!=0 and 1<=deg G<=r+1. Put n=2r+1. There is a nonzero
  integral q in S0 of coefficient infinity norm at most4n^2.
  Consequently ||G||_1<=2^(r+3)n^(5/2), and the r shifts
  G,XG,...,X^(r-1)G are an integral rational spanning family of
  S0 with coefficient infinity norm at most2^(2r) for r>=16.
  Moreover G(1)=0, [GF]_j=0 for r+2<=j<=3r, and 243X-128
  does not divide G in Q[X]. No occurrence of principal spaces,
  noncancelling later discrepancy, or irrationality is asserted.
status: proved
tier: 0
depends_on: [L806]
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T09:20:34Z
---

# Automatic short supply in a principal sum-zero space

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L807_principal_sum_zero_supply/_proof|_proof]]: Pigeonhole supplies one polynomial-height relation. Primitive
factor height pays all shifts. A hypothetical factor 243X-128
would create one too many independent sum-zero relations.

***

**Standing.** Author proof by Plasma AI, tier0, in
[_proof.md](_proof.md). No independent verification is recorded.

**Dependency roles.**
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|L806
bounds a primitive factor from one short multiple]]. The present
argument supplies that multiple by a finite pigeonhole argument.
It does not use L806's later first-discrepancy hypothesis.

At the actual full and untrapped low-score jump levels of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evaluation_division/_index|division-at-one
argument]], a principal whole space already has G(0) a unit at the
same prime. Thus principal short-space supply needs no additional
height hypothesis. The nonprincipal short-space problem and the
principal noncancellation problem remain separate.

The exclusion of 243X-128 is a statement about the common generator.
It does not say that the evaluated tail GF-P is nonzero. In
particular it does not remove L806's first-failure guard.

**How to verify.** Read the four elementary steps of the proof,
including the strict counting inequality and the endpoint divisibility
argument. This is a noncomputational result; no finite search supplies
any of its quantified clauses.

## Roadmap

The stated conditional supply is complete at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/short_image_selection/_index|short-image
sketch]] keeps source-level occurrence and the remaining consumers open.
