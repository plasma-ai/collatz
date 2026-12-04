---
name: theory/models_computation/source_elimination/L10016_haar_affine_absorption
desc: "Almost-sure formal absorption of an affine companion, with a density-one originally affordable merger specialization; no prescribed-integer exclusion follows."
tags: []
sources: []
id: "L10016"
statement: "For every integer state (e,c), put u=3^max(-e,0), v=3^max(e,0), and z=(v*x+c)/u for Haar-distributed x in Z_2. Under the synchronous native shortcut map, the normalized affine relation u_t*z_t=v_t*x_t+c_t reaches (e_t,c_t)=(0,0) at a finite clock almost surely. This remains true after conditioning on any finite source-parity prefix. For the L5511 family A=121033243190+125524238436*j, a natural-density-one set of nonnegative integer parameters j has an actual formal merger of 3^A-10 with 3^(A+1)-1, whose positive head 2^(A+1)-1 has rank below the unchanged original rank R."
status: "proved"
depends_on: ["L5511", "L10014"]
tier: 0
created: "2026-10-28T20:15:00Z"
updated: 2026-10-28T20:22:49Z
---

# theory/models_computation/source_elimination/L10016_haar_affine_absorption

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10016_haar_affine_absorption/_proof|_proof]]: Finite accessibility, a weighted event-clock Lyapunov function, and exact periodic parameter densities prove the stated Haar result.

***

For every integer state (e,c), put u=3^max(-e,0), v=3^max(e,0), and z=(v*x+c)/u for Haar-distributed x in Z_2. Under the synchronous native shortcut map, the normalized affine relation u_t*z_t=v_t*x_t+c_t reaches (e_t,c_t)=(0,0) at a finite clock almost surely. This remains true after conditioning on any finite source-parity prefix. For the L5511 family A=121033243190+125524238436*j, a natural-density-one set of nonnegative integer parameters j has an actual formal merger of 3^A-10 with 3^(A+1)-1, whose positive head 2^(A+1)-1 has rank below the unchanged original rank R.

The [proof](_proof.md) is author-recorded, tier 0. It has not received independent adversarial verification or formal verification.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the original chart and price]],
and [[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_index|L10014 supplies the exact binary parameter isometry]].
The general Haar theorem has a self-contained argument.

Density is in the parameter j, not in the set of all positive starts. Under
the original strong-induction hypothesis H(R), each affordable merger pays
that original. The exceptional set may still contain a specified integer.

**Prior work.** The qualitative assertion also appears in David Leen,
[Quantitative synchronization of Collatz trajectories](https://doi.org/10.5281/zenodo.23268755),
the theorem titled “Uniform pair absorption” and the “Finite boundary trials”
lemma. This is an unrefereed comparison, not a premise or novelty claim.
Its stronger rates and reported Lean development are not used. The argument
here supplies its own qualitative warrant; no source-fidelity examination
is asserted.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|The fixed-original payment analysis]] states the remaining pointwise obligations and the controls. [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence/_index|The common evidence]] checks the finite clauses; it is not an independent examination of an infinite theorem.

## Roadmap

The stated auxiliary conclusion is closed at author standing. Its pointwise use in a complete Collatz proof remains open.
