---
name: theory/g1_tower/L10748_finite_tail_positive_guard
desc: "Arbitrary complete finite-tail reciprocals preserve the positive definite original-source pencil and exclude every nonnegative real root."
tags: []
sources: []
id: L10748
statement: |
  Use the complete binary-defect source definitions of L10746:
  r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
  c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7,
  E_k=sum_(j=0..k)epsilon_j for epsilon_j in{0,1},
  f_k=r^E_k q^binom(k,2)(c0 z0^k+c1 z1^k),
  h_k=sum_(j<k)f_j, B_k(X)=27X+35+c h_k,
  xi=-(35+c sum_(k>=0)f_k)/27 in Q_2.
  Choose a>=1,N>=1 and independently any integers J_k>k for
  a<=k<=a+2N-2. Put W_k=1/(h_(J_k)-h_k). The leading and constant
  matrices of D(X)=det(W_(a+i+j) B_(a+i+j)(X))_(i,j<N) are positive
  definite. D has degree N and all its roots are negative real.
  The positive-leading primitive integer polynomial P obtained after
  full rational denominator clearing has strictly positive coefficients,
  P(M)>0 for every M>=0, and ||P||_1=P(1).
  The published Craven-Csordas adjacent-entry criterion is the external
  positivity premise; no cofinal source-precision or norm bound is asserted.
status: proved
tier: 0
depends_on: ["L10746"]
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:28:52Z
---

# theory/g1_tower/L10748_finite_tail_positive_guard

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10748_finite_tail_positive_guard/_proof|_proof]]: Complete author argument with exact source, content, parameter and scope conditions.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Dependency roles.** [[theory/g1_tower/L10746_positive_source_hankel_guard/_index|L10746 supplies the complete source and native positive definite pencil, on its stated published positivity premise]].

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|original-source construction sketch]]
uses the result at exactly its stated scope. It does not close the
cofinal source/content/height estimate or the arbitrary-H1 selector.

**Integrality and controls.** The integer-polynomial consumer requires one
fixed positive ordinary source. Finite realizers and 2-adic words do not
supply that hypothesis. These algebraic constructions provide no cofinal
supplier for signed or quinary controls. The source-seven affine zero is
not discarded.

**How to verify.** Read the proof and the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/_index|exact evidence scope and finite certificate reduction]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/main.py
```

The general analytic and algebraic statements rely on the written proof;
the explicitly bounded-order claims use the complete exact certificate
reduction. Exploratory positive lifts are not an all-parameter optimum.

## Roadmap

The stated proposition is closed at author standing. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|cofinal original-height estimate and actual-H1 construction]] remain open.

The positivity premise is [[../library/craven_csordas_1998_strict_total_positivity/theorem_2_2|the published adjacent-entry criterion]], at its retained claims-checked reading scope. Its complete proof is not reconstructed here.
