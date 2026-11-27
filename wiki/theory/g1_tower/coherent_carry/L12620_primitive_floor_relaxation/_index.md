---
name: theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation
desc: All consecutive-block primitive difference floors on the rising-depth H1 word admit one fixed real shadow.
tags: []
sources: []
id: L12620
statement: |
  For the formal word R=product_{j>=1}1^j0, let X_j be its head
  coordinates obtained by applying the prescribed affine branches to
  the single real-coordinate parameter M_*=2^64-1.
  For every j,m>=1, |X_(j+m)-X_j|>=2^j 3^(j-1).
  For every sufficiently long actual finite realizer of R whose
  original source is 0 modulo 3, every available such block with
  j>=2 has v_2(x_(j+m)-x_j)=j and v_3(x_(j+m)-x_j)=j-1.
  Thus all these separate primitive integer magnitude floors admit
  the fixed real shadow of a formal H1 word with unbounded depth
  average. The shadow is not asserted to have the prescribed parity
  or to be an integer orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:40:10Z
---

# theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation/_proof|_proof]]: All consecutive-block primitive difference floors on the rising-depth H1 word admit one fixed real shadow.

***

**Standing.** Author-recorded proof, tier 0. No independent review is recorded.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment|quotient analysis]] retains the distinction between word valuations on integer realizers and real evaluations on a forced branch sequence. This strengthens the separate-floor obstruction to arbitrary consecutive-block memory; it does not construct an integer H1 source.

The [proof](_proof.md) supplies the mathematical warrant.
The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared evidence entry point]] reconstructs the finite fixtures; it does not establish an infinite conclusion from samples.

## Roadmap

The stated result is complete. The [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|cumulative original-height bill]] remains open.
