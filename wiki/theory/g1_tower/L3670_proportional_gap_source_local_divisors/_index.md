---
name: theory/g1_tower/L3670_proportional_gap_source_local_divisors
desc: The moving source connection has explicit localized diagonal factors and all-order
  elementary exponents at two, three and five.
tags: []
sources: []
id: L3670
statement: Let T_h be L3669's actual connection, h>=1. Over Z[1/(2a(a+2)),t], t^20=2,
  T_h is equivalent by invertible row and column operations to diag(1,R-1,(R-1)(R-a/2)(R-2/a)),
  R=r^(-h-1). At a=3 its elementary t-adic exponents are (-468h-1116,602,260h+1576),
  and its exponents over Z_3[t] in powers of three are (-6h-44,2h-9,8h+10). At five
  set pi_5=t^4-2, w(pi_5)=1, sigma=w(R-1), tau=w(R+1), omega=w(R-3/2)+w(R-2/3); the
  elementary pi_5-exponents are (0,sigma+min(tau,5),sigma+omega-min(tau,5)). The exact
  rational-coordinate denominator of T_h^-1 has two-part 2^(13h+79) and three-part
  3^(8h+10). These local identities do not bound the ordinary Gram--Schmidt deficit
  of the descended lattice.
status: proved
tier: 0
depends_on:
- L3669
created: '2026-10-27T16:00:00Z'
updated: 2026-10-27T16:15:43Z
---

# theory/g1_tower/L3670_proportional_gap_source_local_divisors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3670_proportional_gap_source_local_divisors/_proof|_proof]]: The moving source connection has explicit localized diagonal factors and all-order elementary exponents at two, three and five. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
precisely the recorded statement; no independent review or formal verification is
claimed. The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3669_proportional_gap_source_connection/_index|L3669 supplies the explicit moving-window matrices and their invertibility]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact construction evidence reconstructs the finite checks and symbolic certificates]].
Finite lattice successes do not establish a cofinal height or basis theorem.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection|Ordinary basis reduction after the explicit local saturation is the remaining structural task]].
