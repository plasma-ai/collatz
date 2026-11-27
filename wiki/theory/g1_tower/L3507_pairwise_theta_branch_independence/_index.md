---
name: theory/g1_tower/L3507_pairwise_theta_branch_independence
title: Pairwise independence of signed theta shifts
desc: Recentering and an invariant-field argument exclude pairwise algebraic closure of distinct signed shifts without asserting joint or specialized-value independence.
tags: []
sources: []
id: L3507
statement: |
  Let a_n,b_n range over finite subsets of Q\{0} and let
  F_(a,s)(X,Y)=sum_(n>=0) a_n X^(n^2+s n)Y^n, with rational s,t.
  After adjoining X^(1/N) to clear their denominators, F_(a,s) and
  F_(b,t) are algebraically independent over Q(X^(1/N),Y) whenever
  s-t is not in 2Z. If t=s+2k, dependence forces every simultaneous
  two-sided limit alpha,beta of the two coefficient sequences to satisfy
  beta_(m-k)=u alpha_m for all integers m, for some u in Q\{0}.
  For a=b and k nonzero, dependence forces eventual 2|k|-periodicity.
  Consequently distinct rational shifts of the Thue-Morse signed series
  Psi are pairwise algebraically independent, and every unsigned Theta
  shift is independent of every Psi shift, including equal shifts.
  These are formal bivariate statements; no joint independence of three
  or more series and no independence of specialized values is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# Pairwise independence of signed theta shifts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3507_pairwise_theta_branch_independence/_proof|_proof]]: Recentering and an invariant-field argument exclude pairwise algebraic closure of distinct signed shifts without asserting joint or specialized-value independence.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/_index|whole-source argument]] explains this result's role and its limits in
the L527 sketch. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|exact evidence]] reconstructs finite sources,
their literal costs and arithmetic controls; finite checks do not replace
the infinite proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
Root separation at controlled integer source height on arbitrary H1 prefixes
remains a separate open obligation in the linked research argument.
