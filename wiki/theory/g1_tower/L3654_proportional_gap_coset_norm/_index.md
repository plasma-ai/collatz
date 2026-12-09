---
name: theory/g1_tower/L3654_proportional_gap_coset_norm
desc: Open cofinal norm estimate for the odd evaluation coset of rectangular proportional-gap minors.
tags: []
sources: []
id: L3654
statement: |
  Specialize L3653 to a=3, eta=1. For n>=20 divisible by 20 let
  h_n=min{||Q||_1: Q in Lambda_n and ell_n(Q)=1}, with
  K_n=(13377/80)n^3+(8127/80)n^2-(1301/20)n.
  Is limsup_(n->infinity,20|n)(K_n+n/2-log2(h_n))/n=+infinity?
  This is a sufficient norm assertion for excluding the specified tape,
  not a claimed necessary characterization or a proved strict weakening.
status: open
depends_on: [L3653]
created: 2026-10-26T23:01:58Z
updated: 2026-12-09T06:46:49Z
---

# theory/g1_tower/L3654_proportional_gap_coset_norm

[[theory/g1_tower/_index|..]]

***

[[theory/g1_tower/L3653_proportional_gap_odd_coset/_index|L3653 defines the nonempty coset and proves that this estimate would exclude every rational compatible bank]].
The relation of this assertion to the strength of the fixed-tape
integer exclusion is unknown; there is no independently confirmed strict
weakening. In particular this page is not a keystone certification.

Finite sampled-generator calculations have positive margins at
$n=4,6,8,10,12$. Those are finite analogues of the same construction,
with their first-packet orders checked directly. They neither cover
the cofinal sequence here nor prove its asymptotic bound.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/failures|The failure account records the volume countermodel, failed shift closure and tested linear compression]].

## Roadmap

Use the exact two-source row displacement and period-ten elimination
to describe the integer module of rectangular minors with its parity
coordinate. The required conclusion is a short member of the odd coset.
A full short basis would suffice but is stronger than needed. A generic
determinant-volume estimate does not suffice; a universal column-shift
operator on coefficient space is false. The source-sensitive module
bound is the next open link.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives|Explicit one-gap generators and varying-order derivative modules]]
give tested source-sensitive presentations for this attack.
The one-gap generators belong to the rectangular lattice here.
Derivative and centered generators define additional modules with
their own value interfaces; their finite success is not a proof
of the particular cofinal assertion on this card.
