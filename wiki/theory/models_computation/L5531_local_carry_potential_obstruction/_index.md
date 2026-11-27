---
name: theory/models_computation/L5531_local_carry_potential_obstruction
desc: "Exact rational infeasibility certificates for five specified local carry-potential classes."
tags: []
sources: []
id: L5531
statement: |
  Define a state (e,k) with e in {1,2} and -2<=k<2^e, its digit
  d(e,k)=(-k*2^(-e)) mod 3 in {0,1,2}, and
  F(a,b)=(e_b,(k_b+2^e_b*d(b))/3-d(a)). For each of the five
  pairs (L,forbidden)=(2,empty),(3,empty),(2,{11}),(3,{111}),
  (3,{111,222}), form the least language of L-state blocks
  containing all permitted initial blocks ((e_i,2^(e_i-1)-2))
  and closed under F on overlapping L-blocks. There are no real
  block densities h, block fluxes f, and exponent-(L-1)-block
  initial fluxes v satisfying all of the following: h is zero on
  zero-carry blocks in that language; for every permitted initial
  exponent block es, h(init(es)) >= indicator(es_0=1)
  +v(es[:-1])-v(es[1:]); for every length L+1 state row R whose
  two L-blocks are in the language,
  h(F(R))-h(R[1:]) >= f(R[:-1])-f(R[1:]). Here F(R) applies F
  to consecutive states. The five language sizes are respectively
  84,648,70,602,464. Rational nonnegative combinations of the
  inequalities give 0>=1. These are obstructions only to the
  specified local monotonicity conditions on these overapproximated
  languages, not to arbitrary global carry arguments.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5531_local_carry_potential_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5531_local_carry_potential_obstruction/_proof|_proof]]: Finite overlap languages, local flux inequalities, and exact Farkas certificates with their precise scope.

[[theory/models_computation/L5531_local_carry_potential_obstruction/evidence/_index|evidence/]]: Exact solver-free verification of five rational carry-potential infeasibility certificates.

***

The [proof](_proof.md) defines the finite systems and explains how their
retained rational certificates refute them. The
[evidence](evidence/_index.md) reconstructs each language and verifies the
linear identities using exact rational arithmetic, without an optimization
solver.

**Standing.** Author-recorded finite obstruction, tier 0. No independent
review or Lean proof is claimed. The language is an invariant local
overapproximation of actual cyclic trajectories; the distinction is
essential. Its spurious global configurations may cause infeasibility.

## Roadmap

The five stated classes are excluded. The
[[research/models_computation/constructive_cycle_residuals/carries|synchronized carry construction]]
explains their intended role at the noncollision gap and why the result
leaves global, longer-range, and height-dependent conditions open.
