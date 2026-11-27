---
name: theory/g1_tower/L3871_paid_two_bank_circuit
desc: A signed two-bank circuit has an exact residual-factor and height price, with integer source ancestry.
tags: []
sources: []
id: L3871
statement: >
  For nonzero integers x,t,z with x+t=z and gcd(x,t)=1, and h outside {0,x,z}, put a=x-h,b=z-h. The triples (x,-h,-a),(a,t,-b),(h,b,-z) have pairwise coprime full gcds g1=gcd(x,h),g2=gcd(a,t),g3=gcd(h,z). Put G=out(g1*g2*g3), V=out((h/(g1*g3))*(a/(g1*g2))*(b/(g2*g3))), H0=max(|x|,|t|,|z|), and Hprod the product of the primitive vertex heights. For out removing 2 and an odd prime q, product R_vertex/R_arc=Hprod/(H0*G*V^2). Its weighted reward gain is (1-epsilon)log2(Hprod/H0)-log2 G-2log2 V. Every internal value has an integer original-column lift. This does not assert disjoint interval supports, ranks or an H1 consumer.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:03:09Z
---

# theory/g1_tower/L3871_paid_two_bank_circuit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3871_paid_two_bank_circuit/_proof|_proof]]: Full argument and exact limitations of L3871.

***

**Standing.** Author-recorded proof, tier 0; no independent review or L527 solution is claimed. The full argument is in [_proof.md](_proof.md).

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/_index|complete consumer analysis]] records the scoped counterexamples, controls, finite optima and remaining H1 gap.

**How to verify.** Read the proof and run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/main.py` from the repository root.

## Roadmap

The stated algebraic result is complete at author standing. A useful cofinal estimate on one H1 source remains open.
