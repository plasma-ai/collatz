---
name: theory/g1_tower/L3724_residual_block_moments
title: Exact residual moments of free parity blocks
desc: Distinct affine block roots give an exact fourth moment, while actual source specialization contributes a signed multiplicity sum rather than a relation count.
tags: []
sources: []
id: L3724
statement: |
  Fix a nonempty finite binary parity word for the shortcut ax+c map, with odd a>=3
  and c in {-1,1}. Mark its affine states by z=(a-2)x+c on odd states
  and z=(a-2)x on even states. In the free multiplicative group of
  rational functions of the source, the marks have one distinct linear
  root per maximal parity block. Put X=s chi(a/2), Y=s chi(1/2),
  Q=(1-X)(1-Y), Phi^0=sum_(t<N) s^t chi(z_t), W^0=Q Phi^0.
  If the B blocks have lengths d_beta, then S1=integral|W^0|^2=4B and
  S2^0=integral|W^0|^4=36B+4 sum_(beta<gamma) C_(beta,gamma), where
  C=24+12[d_beta=d_gamma] for equal parity and
  C=(4+2[d_beta=1])(4+2[d_gamma=1]) for opposite parity.
  Hence S2^0<=72B^2-36B, with equality for all length-one blocks.
  At an actual positive integer source with positive nonzero marks,
  S2-S2^0 is exactly the signed sum of pair products of coefficients
  that coalesce in the specialization of (W^0)^2. It can be negative
  or zero in the presence of nontrivial source relations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Exact residual moments of free parity blocks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3724_residual_block_moments/_proof|_proof]]: Affine root separation, independent root phases and exact coefficient coalescence prove the residual moment formula.

[[theory/g1_tower/L3724_residual_block_moments/evidence/_index|evidence/]]: Exact affine-polynomial convolutions check the reference moment, signed actual collisions, periodic multiplicities and switch specialization.

[[theory/g1_tower/L3724_residual_block_moments/source_budget|source_budget]]: A layer-cake lower bound forces large signed fourth-moment excess under a small-energy supplier, without turning it into a count of primitive equations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
the block roots, the exact moment and its specialization. The
[evidence](evidence/_index.md) checks the algebra on every binary word
of lengths one through six for five branch parameters, and replays
the retained actual-source counterexamples. No independent verification
is recorded.

The reference group treats distinct linear factors of the free source
as independent generators, together with positive rational constants.
Actual specialization is at one positive ordinary integer, with its
entire prefix retained. Negative or zero evaluated marks are outside
the actual-character assertion.

The [signed source budget](source_budget.md) derives a necessary
fourth-moment budget for bounded complete energy. A periodic signed
control has cubic excess but only one primitive source equation. Thus
neither an unsigned count nor a count of primitive equations is this budget.

## Roadmap

This closes the reference-moment calculation in the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block L527 sketch]].
It supplies a necessary source-correlation condition, not an upper
bound on complete energy. The
[[theory/g1_tower/L3725_source_fibre_residual_corrections/_index|source-fibre construction]]
retains the signed coefficients when building actual corrections.
Its cumulative estimate remains open.
