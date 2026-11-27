---
name: theory/g1_tower/L12393_paid_order_transport
desc: Full odd-dual order restriction and explicitly paid metric transport.
tags: []
sources: []
id: L12393
statement: |
  For a full literal contact class A=tau+Gamma at fixed order, grade, weight
  and absolute valuation, a feasible strengthening by integral zero rows
  restricts Gamma primitively and projects the entire odd dual onto the new
  real span. For one independent row, with Gram blocks A,B,B',D in an extended
  basis and S=D-B'A^(-1)B, and with the surviving odd offset in child
  coordinates alpha, the old squared minimum is the minimum of
  m'A^(-1)m+(j-B'A^(-1)m)^2/S over all integral m,j with m.alpha in Z+1/2;
  the new minimum omits the second term. Thus max(0,mu_old^2-1/(4S))
  <=mu_new^2<=mu_old^2. For several rows, 1/(4S) is replaced by the
  squared covering radius of the complete quotient dual. If an injective
  class map has norm at most L, then lambda_new<=L lambda_old and
  mu_new>=mu_old/L. For z^s transport from common grade G and weight wc
  to G' and wc', when all degree layouts fit, one may take
  L=max(wc'/wc,2^s*3^(G'-G-s)); the absolute valuation increases by s.
  The complete-prefix and coefficient/joint metric bounds are as stated
  in the proof. These statements assert no quantitative H1 gain.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:28:50Z
---

# theory/g1_tower/L12393_paid_order_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12393_paid_order_transport/_proof|_proof]]: Full odd-dual order restriction and explicitly paid metric transport.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes exactly the card's scope. No independent whole-statement review
or Lean proof is claimed; L527 remains open.

**How to verify.** Read the argument and run
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/evidence/_index|the complete exact evidence entry point]],
whose finite checks and asymptotic limitations are stated separately.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/_index|The full-class research sketch]]
places this result beside the unresolved arbitrary-H1 price estimate.

## Roadmap

The stated result is established at author scope.
The whole H1 supplier and useful increasing-excess estimate remain open.
