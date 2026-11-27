---
name: theory/g1_tower/L12394_odd_ideal_layer_saturation
desc: Complete high binary layers stabilize at the ceiling with its odd ideal factor.
tags: []
sources: []
id: L12394
statement: |
  Let K be a Euclidean lattice and f:K->Z a nonzero integer functional
  with f(K)=delta Z, delta>0. Set nu=v2(delta), L=ker f, choose f(u)=delta,
  write u=p+w with p perpendicular to span L, and put R=||p||>0.
  For the entire class 2^h u+L+2^(h+1)Zu, its odd-dual minimum mu_h
  satisfies mu_h<=2^(-h-1)/R and equals that bound whenever
  2^(-h-1)/R<=lambda_1(L*); if L=0 equality holds for every h.
  Thus 2^(nu+h+1)mu_h=2^nu/R at every sufficiently high layer and
  sup_h 2^(nu+h+1)mu_h=2^nu/R, not delta/R in general.
  The primal minimum lies between 2^h R and sqrt(4^h R^2+rho(L)^2).
  In a joint contact embedding with f(a,b)=Ca+b,
  2^nu/R<=sqrt(C^2+1)/odd(delta). The seed2, grade1, order1, weight1
  example has delta/R=3 while every scaled odd-dual minimum equals1.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:28:50Z
---

# theory/g1_tower/L12394_odd_ideal_layer_saturation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12394_odd_ideal_layer_saturation/_proof|_proof]]: Complete high binary layers stabilize at the ceiling with its odd ideal factor.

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
