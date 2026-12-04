---
name: theory/g1_tower/L3342_paired_thue_source_obstruction
desc: |
  Paired Thue reset sources admit no fixed finite linear recurrence with coefficients rational in the geometric phase variable.
tags: []
sources: []
id: L3342
statement: |
  Put sigma_m=(-1)^(binary digit sum of m), t_m=(1-sigma_m)/2,
  b_j=1+ceil(j/3), and d_j=b_j+t_j. Fix q in {3/2,5/2} and
  eta in {1,-1}. Pair the recurrence y_(j+1)=(q^d_j y_j+eta)/2
  at Y_m=y_(2m). Its source is
  F_m=eta(q^(b_(2m+1)+1-t_m)+2)/4.
  For each s in {0,1,2}, there are no rational functions
  P_0(Z),...,P_R(Z),Q(Z) over Q, with some P_j nonzero,
  such that sum_(j=0..R) P_j(q^ell) F_(3(ell+j)+s)=Q(q^ell)
  for every sufficiently large ell. Consequently this phase source
  cannot be a coordinate of a fixed finite-dimensional affine linear
  state recurrence with coefficients rational in q^ell.
  [an obstruction to fixed finite additive-shift source systems;
  growing-order operators, doubling identities, primitive heights,
  and positive-integer realizability are not decided]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:44:47Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L3342_paired_thue_source_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3342_paired_thue_source_obstruction/_proof|_proof]]: Finitely many window polynomials force eventual periodicity, which contradicts each phase of the paired Thue source.

[[theory/g1_tower/L3342_paired_thue_source_obstruction/evidence/_index|evidence/]]: Exact finite checks of paired and complementary Thue sources, original-bank series, and doubling identities.

***

**Standing.** Author-recorded proof. The all-order obstruction follows
from a finite-alphabet recurrence lemma and an elementary proof that
each of the three Thue subsequences is not eventually periodic.
The [proof](_proof.md) retains both offset signs and both multipliers.
The [evidence](evidence/_index.md) checks the paired recurrence directly
and the exact same-bank series decomposition used in the continuation.

Pairing removes the binary term from the homogeneous two-step factor.
It does not restore the finite-source annihilator used by
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|the exact-ramp mixed-grid supplier]].
This theorem rules out a fixed finite system of additive shifts as that
repair. It does not rule out all annihilators of each finite prefix.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonperiodic_sources|nonperiodic source calculation]]
gives exact doubling identities and the unresolved same-bank size problem.
Neither this obstruction nor irrationality of an auxiliary sum would
prove that the actual original bank is irrational.

## Roadmap

The stated obstruction is closed at author standing. A growing-order
construction or a quantitative estimate using the original integer bank
would require a separate argument.
