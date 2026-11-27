---
name: theory/g1_tower/L3857_terminal_state_cofactor_price
desc: The preceding unit clock forces a ternary residual, but the complete terminal norm retains both outside state cofactors.
tags: []
sources: []
id: L3857
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  At a unit terminal toll let P_m/t_m=3^d u and 3^d u+1=2^k v,
  where d>=1 and u,v are positive and prime to six. If the preceding
  toll is unit and its prefix has the strict stated valuations, write
  2^a_star u=3^d_star u_star+1. Then full phase erasure at a_star
  has residual 3^d u-3^d_star u_star, with ternary valuation at least
  min(d,d_star) when nonzero. For every nonzero terminal erasure
  residual and a>=0,
  R_a<=max(2^max(a-k,0)/v,2^max(k-a,0)/u).
  In particular a=k gives R_a<=1/min(u,v). For literal consecutive
  unit-even-letter tolls with v3(P_m)=p_(m-1), a_star=d+1;
  when d>=2 its forced comparison satisfies Phi<=k.
  The valuation hypothesis is necessary: the actual two-step row
  8=5+1+2 has a_star=1 and v3((5+1)/2)=1.
status: proved
tier: 0
depends_on: [L3856]
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3857_terminal_state_cofactor_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3857_terminal_state_cofactor_price/_proof|_proof]]: Proof and exact scope of L3857.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the hypotheses, complete prices, and finite scope. No independent
verification or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3856_bounded_pivot_phase_erasure/_index|L3856]] defines the complete one-pivot erasure norm and original-column lift.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|paid-consumer argument]] explains the remaining
cofinal weighted bound and original-source obligations. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|executable evidence]] reconstructs the finite
witnesses and both control charts.

## Roadmap

The stated algebraic result is complete at author standing. The cofinal
weighted upper consumer and signed source-rank theorem remain open.
