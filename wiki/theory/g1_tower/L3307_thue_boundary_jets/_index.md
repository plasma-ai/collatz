---
name: theory/g1_tower/L3307_thue_boundary_jets
desc: |
  The literal Thue reset series has an irrational first boundary jet,
  exact single-boundary factor collapse, and rational coupled jets.
tags: []
sources: []
id: L3307
statement: |
  Let t_i be binary digit-sum parity, p_(2i)=2i^2+4i+t_i,
  p_(2i+1)=2i^2+6i+3, and Phi(Z)=sum_j 2^j Z^(p_j).
  In Z_2, Phi(1)=-1 and Phi'(1)=2/3+sum_i t_i 4^i is irrational.
  For integral polynomials A,B and K>=1, B Phi-A has its first K
  Hasse jets zero at 1 if and only if A=(Z-1)^(K-1)A0,
  B=(Z-1)^(K-1)B0 with A0(1)+B0(1)=0. The identity
  R(Z)=(1+Z)Phi(Z)+(Z-1)Phi(-Z)
  =2 sum_i 4^i Z^(2i^2+4i+1)+4 sum_i 4^i Z^(2i^2+6i+3)
  holds formally and dyadically; all its Hasse jets at 1 are rational,
  and Phi(-1)+2Phi'(1)=5/3. These are boundary statements, not
  irrationality of Phi(2/3) or a cofinal short-form bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:50:00Z
updated: 2026-10-27T20:02:51Z
---

# theory/g1_tower/L3307_thue_boundary_jets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3307_thue_boundary_jets/_proof|_proof]]: Dyadic summation, binary nonperiodicity and exact factor division determine the true boundary jets.

***

**Standing.** Author-recorded, tier 0; not independently reviewed.
The [proof](_proof.md) derives the exact boundary values and records
the coefficient cost of removing forced factors.

These identities test whether literal-word boundary information can
improve the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/boundary_tests|paid source construction]].
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/evidence/_index|Finite evidence]]
checks residues, source inclusions and coupled constraints. It cannot
prove the irrationality assertion by finite residues alone.

## Roadmap

Exact jets at one boundary force removable common factors. Coupling the
two boundaries avoids that particular collapse, but its quantitative
benefit remains open. Rationality of Phi(2/3) is not known to imply
rationality of Phi(-2/3).
