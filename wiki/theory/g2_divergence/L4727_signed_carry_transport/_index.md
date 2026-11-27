---
name: theory/g2_divergence/L4727_signed_carry_transport
title: Signed carry transport and bounded-scale H2 equivalence
desc: Actual bounded signed carries transport divergence and potential; bounded absolute scale also preserves H2 through arbitrary orientation changes.
tags: []
sources: []
id: L4727
statement: >-
  Let x_j,y_j be the actual accelerated odd histories of two fixed positive
  odd integers for 3x+1, with a_j=v2(3x_j+1), e_j=v2(3y_j+1),
  L_j=sum_(i<j)a_i and E_j=sum_(i<j)e_i. Choose any integer s0 and put
  s_j=s0+L_j-E_j and q_j=2^(-s_j)*y_j-x_j. If |q_j|<=C for all j,
  where C>=1 is a fixed integer, then s_j>=-B for all j, with
  B=floor(log2((C+1)(3C+1))). If x diverges, then y diverges and
  Lambda(y_0)=2^s0*Lambda(x_0), where Lambda is the limiting normalized
  potential. If x diverges and s_j>=0 for all j>=J, then q_j>=0
  for every j>=J.
  Independently of divergence, if |s_j|<=S for all j and a fixed integer
  S>=0, then the two shortcut histories have H2 simultaneously. The same
  H2 conclusion holds if the scale and carry bounds hold eventually.
status: proved
tier: 0
depends_on: [L4706]
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:22:38Z
---

# Signed carry transport and bounded-scale H2 equivalence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4727_signed_carry_transport/_proof|_proof]]: A negative-scale lattice estimate and a centered-carry run comparison prove the stated transport clauses.

***

**Standing.** Complete author-recorded proof, tier 0. The finite checks
are supplementary; no independent verification or solution of L528 is asserted.

For the positive shortcut map, depth is d_t=v2(T^t(n)+1), including
zero at even states. A time t is present-dominated if
3d_(t+h)-2h<=3d_t for every h>=0. H2 means cofinal such times with
one common finite depth bound. All sources below are fixed ordinary
positive integers, and all odd-step exponents are their actual valuations.

**Dependency roles.**
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706 supplies finite positive limiting potential and divergent multiplier]]
for the divergence and negative-branch clauses. The bounded-scale
H2 equivalence itself is an elementary lattice and depth argument.

The complete argument is in [_proof.md](_proof.md). Its envelope
criterion is stronger than a comparison of individual future records:
bounded future depth envelopes along cofinal times suffice for H2.

## Roadmap

All stated conditional transport clauses are proved at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/_index|signed companion construction]] retains the open
ordinary-source supplier and the unbounded-positive-scale H2 input.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/evidence/_index|exact finite evidence]] tests the recurrences,
run matching, envelopes, and signed and quinary controls. It proves
no infinite occurrence statement.
