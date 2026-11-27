---
name: theory/models_computation/L7956_native_gap_duality
desc: |
  L7956: coefficient-three native pairs obey an exact difference map with computable multiplicity. Uniform logarithmic survival of that map would bound literal mechanical paths logarithmically.
tags: []
sources: []
id: L7956
statement: |
  For c=1 define A_c(x)=(2*x-1)/3 on x=2 mod3 and
  B_c(x)=floor(4*x/3) on positive x not divisible by3. For c=-1 use
  A_c(x)=(2*x+1)/3 on x=1 mod3 and B_c(x)=ceil(4*x/3) on the same
  B-domain. For any driver u in {A,B}^q, two native inputs of positive
  difference d follow G_A(d)=2*d/3 (defined only if3 divides d) and
  G_B(d)=floor((4*d+1)/3). Such translated native pairs exist iff G
  survives u; their lower-input classes modulo3^q number 2^b0, where
  b0 counts B-steps entered with gap divisible by3. This also holds
  for d=0 with coincident pairs. With two initial odd inverse steps,
  let S_u be the native endpoint classes modulo Q=3^(q+2). For
  0<=h<Q, the cyclic correlation #{rho in S_u:rho+h in S_u} is zero
  if9 does not divide h; otherwise it is the preceding pair count for
  d=4*h/9. Finally, if every positive d surviving k blocks of every
  phase of the critical mechanical driver has k<=C*log2(d+1), then
  every literal L7952 path at multiplier3 with q blocks and endpoint y
  has q<=2*(floor(C*log2(y))+1), for either sign.
status: proved
tier: 0
depends_on: [L7952]
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:36:33Z
---

# theory/models_computation/L7956_native_gap_duality

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7956_native_gap_duality/_proof|_proof]]: Proof of L7956, with its hypotheses, controls and exact limitations.

***

**Dependency roles.**
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]]
specifies the restricted family used by the conditional conclusion.
The [proof](_proof.md) derives the gap maps and exact multiplicity
without assuming a depth estimate.

**Standing.** Author-recorded proof, tier 0. The implication is proved;
its logarithmic hypothesis is the open
[[theory/models_computation/L7957_mechanical_gap_survival/_index|L7957]].
No independent review, keystone certification or boundedness proof is
claimed.

**How to verify.** The
[[research/record_depth_duality/evidence/_index|finite research evidence]]
compares native adjacent pairs, cyclic correlations, repeated windows
on literal paths, and the explicit multiplier-five failure.

## Roadmap

The native-pair characterization and conditional bridge are proved.
[[research/record_depth_duality/gap_survival|The gap-survival route]]
retains all phase cells and signed corrections for the unproved input.
Even that input would still leave all-wide coverage and FAST open.
