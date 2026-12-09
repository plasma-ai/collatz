---
name: theory/g1_tower/L12230_exact_root_carry_price
desc: "Complete actual-root carries give a finite phase test and a sharp positive-conductor original-norm boundary."
id: L12230
statement: |
  Let C>=2 be an integer and I a full-rank odd-saturated sublattice
  of Z[X]_(<=d), d>=1, with I(C)=2^nu Z. Let b_i be the least
  nonnegative integer such that 2^b_i(X-C)X^i belongs to I, 0<=i<d.
  Every J in I with J(C)=2^nu has, modulo the span G of these root
  vectors, a unique representative sum a_i X^i with
  0<=a_i<C*2^b_i for i<d. Put L=sum_(i<d) a_i C^i and
  H=sum_(i<d)(C*2^b_i-1)C^i. Its original norm is
  2^nu+2*max(L-2^nu,0). If 2^nu>H, every such representative has
  nonnegative coefficients and positive top coefficient, norm 2^nu,
  power-of-two coefficient content, and positive primitive conductor.
  If [Z^(d+1):I]=2^a and I0=ker(evaluation_C|I), then
  |I0/G|=2^(sum b_i-a+nu). Thus the nonnegative exact-value section
  problem has this finite set of complete root phases.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L12230_exact_root_carry_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12230_exact_root_carry_price/_proof|_proof]]: Complete author argument, retained finite certificates and exact limitations.

***

The [proof](_proof.md) states the full argument and its limits.
**Standing.** Author-recorded, tier 0. No independent or formal warrant.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|exact finite replay of the declared controls]].
It reconstructs complete images and integral lifts. It does not establish
the cofinal H1 input in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|original-source proof sketch]].

## Roadmap

The stated actual-root carry phase test and sharp positive-conductor boundary are closed at author standing (tier 0; no independent review or Lean formalization). Establishing the cofinal H1 input in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|the original-source residual-price sketch]] remains open.
