---
name: theory/g2_divergence/L4540_depth_deletion_minimum_prefix
title: "Paid depth deletion and its finite-minimum limitation"
desc: "The half-source joins after a multi-even first gap, while arbitrarily long shallow minimum histories permit an immediate unbounded-depth output burst."
tags: []
sources: []
id: L4540
statement: |
  Write n=2^d u-1 with u odd and d>=2, and put m=(n-1)/2.
  Then (u(m),d(m))=(u,d-1). If v2(3^d u-1)>=2, then
  T^(d+2)(n)=T^(d+1)(m). A lexicographic (u,d) minimum of divergent
  H2 positive integers therefore has first gap one. At its next odd
  endpoint, with depth a and odd part u', one has
  2^(a+1)u'=3^d u+1 and 2^(a+1)<=3^d+1/u.
  For every odd N>=3, the ordinary positive pair
  n=8^N-5, m=(n-1)/2 has a (110)^N input prefix of depth at most
  two, with original least forward (u,d) and least maximal-consecutive-
  odd-ancestor order throughout that prefix. Its forward J_p values
  for p>=1 are at least J_p(n). Yet d(T^3(m))=3N-4.
  These histories do not imply a uniform output-depth bound.
status: proved
tier: 0
depends_on: [L4532]
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# Paid depth deletion and its finite-minimum limitation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_proof|_proof]]: The half-source joins after a multi-even first gap, while arbitrarily long shallow minimum histories permit an immediate unbounded-depth output burst.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or whole-target proof is asserted.

The finite examples are not asserted divergent or globally minimal in the divergent H2 set. Their output burst occurs at time three and does not refute a whole-future theorem or a source-dependent transient.

**Dependency role.** [[theory/g2_divergence/L4532_stable_height_minimum/_index|L4532 provides the original stable minimum to which the merger restriction applies]]. The literal identity and positive counterexample family are derived below.

## How to verify

Read the [argument](_proof.md), then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|exact replay]]. Finite tests check
identities and witnesses; the quantified conclusion rests on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] retains the original-source
and whole-future obligations that remain open.
