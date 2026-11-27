---
name: theory/g1_tower/coherent_carry/L12619_local_switch_obstruction
desc: Depth-weighted complete-word defect switches on late pd triples have quadratic cost and primitive determinant one.
tags: []
sources: []
id: L12619
statement: |
  For d>=3 let F_d(z)=(3^d-2^(d+1))z+3^d-2^d and
  P_d(z)=(d/2)v_2|F_d(z)|. There are convergent positive integer
  orbits with successive complete runs 1^d0,1^(d+1)0,1^(d+2)0
  at consecutive pd run heads after the original bitlength.
  At their first shared head y, P_(d+1)(y)-P_d(y)=(d^2+5d+3)/2.
  The determinant of F_d and F_(d+1) is -6^d, with primitive part one
  after removing 2 and 3 factors. Consequently no finite constant C
  bounds all these switches by C times the preceding block length
  plus C times the logarithm of that primitive part.
status: proved
tier: 0
depends_on: [L12617]
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:40:10Z
---

# theory/g1_tower/coherent_carry/L12619_local_switch_obstruction

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12619_local_switch_obstruction/_proof|_proof]]: Depth-weighted complete-word defect switches on late pd triples have quadratic cost and primitive determinant one.

***

**Standing.** Author-recorded proof, tier 0. No independent review is recorded.

**Dependency role.** [[theory/g1_tower/coherent_carry/L12617_late_pd_completion/_index|L12617 supplies full-future pd completion and placement after the original height]]. The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment|quotient repair]] uses this obstruction only against a local primitive-determinant payment. A cumulative reserve depending on the original height is not refuted.

The [proof](_proof.md) supplies the mathematical warrant.
The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared evidence entry point]] reconstructs the finite fixtures; it does not establish an infinite conclusion from samples.

## Roadmap

The stated result is complete. The [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|cumulative original-height bill]] remains open.
