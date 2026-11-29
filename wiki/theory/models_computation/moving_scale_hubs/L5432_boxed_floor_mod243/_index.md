---
name: theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243
title: "A short boxed predecessor floor of exponent 21/32"
desc: "An exact 162-class certificate constructs fertile short predecessors; the same minimum-of-lifts kernel has a three-quarter ceiling."
id: "L5432"
statement: "For every fertile positive odd b and X>=64b, at least 2^(-46)(X/b)^(21/32) distinct fertile odd integers reach b with every ordinary path value at most X and at most 1+ceil(32 log_2 X) odd edges. At least 2^(-47)(X/b)^(21/32) such predecessors reach b within (9/4)log_2(X/b)+77 ordinary shortcut steps. For the one-step minimum-of-three-lifts kernel defined in the proof, no positive subsolution exists at any modulus 3^d, d>=2, when theta>=3/4, even allowing all inverse exponents and t(1)=0."
status: "proved"
tier: 0
lean: Collatz.L5432.claim
depends_on: ["L149", "L5428", "L5412", "L5416", "L40", "L52", "L5405", "L5413"]
created: "2026-10-27T01:20:00Z"
updated: 2026-11-24T18:27:42Z
---

# A short boxed predecessor floor of exponent 21/32

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock|_clock]]: An exact rational potential retains the 21/32 floor with ordinary time coefficient 9/4.

[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_proof|_proof]]: An exact 162-class certificate constructs fertile short predecessors; the same minimum-of-lifts kernel has a three-quarter ceiling.

***

Here fertile means not divisible by 3. The map is the shortcut
\(T(n)=n/2\) on even integers and \((3n+1)/2\) on odd integers.
An odd edge follows one odd step and all subsequent halvings to the next odd
integer. The path ceiling also holds for the unshortened odd step.

The [[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|retained certificate arithmetic]]
supplies integer tests for rational branch weights. The
[[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_index|constructive short-subset induction]]
is applied to a separate vector modulo 243, retained in the shared evidence as
`assets/boxed_243_21_32.json`. This is a finite rational certificate, not an
import of the published unboxed exponent 0.84.

The ceiling concerns this precise retarded, one-step, minimum-of-lifts kernel.
It does not rule out other boxed constructions or different depth budgets.

**Standing.** Proved by the argument in [_proof.md](_proof.md), with the
ordinary-time refinement of [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock|_clock]].
The declaration named in the `lean:` field, `Collatz.L5432.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean
declarations of L149 and L5428, and through them those of L40, L52, L5405,
L5412, L5413 and L5416. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0).

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.

The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock|ordinary-time refinement]] retains at least 2^-47(X/b)^(21/32) distinct boxed predecessors within (9/4)log_2(X/b)+77 shortcut steps. Its rational certificate is author-recorded at tier 0.
