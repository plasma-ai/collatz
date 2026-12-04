---
name: theory/models_computation/sparse_transport/L8091_aligned_projection_localization
title: "L8091: Native detecting projections and aligned saturation"
desc: "Native detecting projections and aligned saturation."
tags: []
sources: []
id: "L8091"
statement: "In the positive integer recurrence B Y_(j+1)=A Y_j+Md epsilon_j with binary epsilon_j, A=3^40, B=2^63, M=A-B, d=3^19, fix a starting time t and let an integer filter f of degree p have zero source value and first nonzero digit convolution delta_f at q>=w-1; set D=p+q and assume all digits through D+w-1 are available. Its first-discrepancy projector P=det(EJ)I-J adj(EJ)E has integral columns spanning ker_Q E and source values det(EJ)Y_(t+i)!=0, with B|delta_f. For two such aligned filters f and f+g (or f-g), the sum Gamma of their primitive-column lattices in Lambda=ker_Z E contains h^w Lambda, h=gcd(delta_f,delta_g). If h=2^a, exact dyadic saturation reaches Lambda in at most aw full steps. For any such full-rank sublattice Gamma, every detecting vector has l1 norm at least gcd Z(Gamma)/max_i Y_(t+i). No uniform affordable coefficient bound or aligned-filter supply is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:17:53Z
---

# L8091: Native detecting projections and aligned saturation

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8091_aligned_projection_localization/_proof|_proof]]: Complete author argument and exact limitations.

***

In the positive integer recurrence B Y_(j+1)=A Y_j+Md epsilon_j with binary epsilon_j, A=3^40, B=2^63, M=A-B, d=3^19, fix a starting time t and let an integer filter f of degree p have zero source value and first nonzero digit convolution delta_f at q>=w-1; set D=p+q and assume all digits through D+w-1 are available. Its first-discrepancy projector P=det(EJ)I-J adj(EJ)E has integral columns spanning ker_Q E and source values det(EJ)Y_(t+i)!=0, with B|delta_f. For two such aligned filters f and f+g (or f-g), the sum Gamma of their primitive-column lattices in Lambda=ker_Z E contains h^w Lambda, h=gcd(delta_f,delta_g). If h=2^a, exact dyadic saturation reaches Lambda in at most aw full steps. For any such full-rank sublattice Gamma, every detecting vector has l1 norm at least gcd Z(Gamma)/max_i Y_(t+i). No uniform affordable coefficient bound or aligned-filter supply is asserted.

## Scope and significance

A source-image gcd gives a lower bound against every integer combination,
not merely an observed LLL price. Pairing filters repairs source-specific
torsion, but the prime support of the remaining index does not pay the
independent direction norms needed by the native consumer.

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) states every consumed
algebraic and arithmetic input. No external source theorem is imported.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact finite evidence checks the constructions, complete original-source inputs and controls]].
Run its documented entry point from the repository root. The finite checks
do not prove an all-width coefficient estimate.

## Roadmap

No obligation remains for the stated proposition.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel sketch retains the native supply, coefficient-price and full positive residual gaps]].
