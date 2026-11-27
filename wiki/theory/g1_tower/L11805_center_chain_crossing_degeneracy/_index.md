---
name: theory/g1_tower/L11805_center_chain_crossing_degeneracy
desc: "Positive shifted banks allow crossing zero subsums even when both chain residuals are nonzero."
tags: []
sources: []
id: L11805
statement: |
  For a B=2 chain as in L11803 with both Q_1 and Q_2 nonzero, a proper nonempty subsum of (y_0,y_1,y_2,y_3) vanishes if and only if either y_0+y_3=y_1+y_2=0 or y_0+y_2=y_1+y_3=0. The pair y_0+y_1 cannot vanish because the middle shifted bank is positive. For any two-edge positive integer path, integer centers can give cleared shifted banks A_0=2^K_0, A_1=3^D_0+2^K_1, A_2=3^D_1 with L=1. Both residuals are nonzero and the primitive relation is (3^D_0,2^K_1,-3^D_0,-2^K_1), which has crossing vanishing pairs and is not endpoint transport. On the retained actual word starting at 27, centers (57,40,706) give primitive relation (9,32,-9,-32) and fully paid W_star=12877440. For any B, positivity of all nonzero Q_b does imply that no proper nonempty subsum vanishes after deleting zero terms. No general price-preserving deletion of degenerate components is asserted. [map: shortcut T normalized positive paths]
status: proved
tier: 0
depends_on: ["L11803"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:23:55Z
---

# theory/g1_tower/L11805_center_chain_crossing_degeneracy

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11805_center_chain_crossing_degeneracy/_proof|_proof]]: Positive shifted banks allow crossing zero subsums even when both chain residuals are nonzero.

***

The [complete proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803 supplies the full-content relation, price and height bounds]].

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/_index|The original-word sketch]] identifies the
remaining cofinal supplier and its relation to the fixed-dimensional
consumer. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/_index|The portable exact evidence]]
recomputes the finite domains and witnesses, with all prices paid.

## Roadmap

The stated result is closed at author standing. The actual-word cofinal
upper-price supplier and growing-dimension loss remain open.
