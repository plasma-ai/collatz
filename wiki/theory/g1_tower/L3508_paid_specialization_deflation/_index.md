---
name: theory/g1_tower/L3508_paid_specialization_deflation
title: Literal norm control for specialization deflation
desc: Removing a common power of px minus two has an explicit binomial cost in the full source norm.
tags: []
sources: []
id: L3508
statement: |
  For odd p>=3, b>=1 and an integer polynomial P(x,z) of x-degree
  at most L, set W_(L,b)(P)=sum_(i,k)|P_(i,k)|2^i p^(L-i)b^k.
  If P=(px-2)^m Q with 0<=m<=L and Q integral, then
  W_(L-m,b)(Q)<=binom(L,m)(2p)^(-m)W_(L,b)(P).
  For a nonzero P, removing the maximal common power of px-2 from
  all its z-components gives an integral Q with Q(2/p,z) nonzero.
  If a nonzero component A has integer coefficient height H, that
  common multiplicity is at most log_p H. Formal order of P(x,f(x))
  is unchanged by this removal for every formal series f over Q.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# Literal norm control for specialization deflation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3508_paid_specialization_deflation/_proof|_proof]]: Removing a common power of px minus two has an explicit binomial cost in the full source norm.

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
