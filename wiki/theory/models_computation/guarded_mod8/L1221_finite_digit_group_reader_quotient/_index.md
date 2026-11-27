---
name: theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient
desc: "The exact arithmetic reader quotient and fixed-length progression law for arbitrary finite digit groups."
tags: []
sources: []
id: L1221
statement: |
  Let G=<u,v> be a finite group, t=v^(-1)u, and N the normal closure
  of u^(-1)tut^(-2). Then G/N is C_r semidirect C_p, with r odd,
  u of order p, u^(-1)tu=t^2, and A(X)N=u^ell t^(-X) for every
  ell-digit binary word of value X. The irreducible unitary representations
  with an infinite norm-one binary Fourier chain are exactly those trivial
  on N; every other irreducible has uniform exponential Fourier contraction.
  Write r=3^v r', gcd(r',3)=1. For every fixed positive relative interval
  length delta, there is C_G,delta such that, if I lies in one binary-length
  interval of length ell, |I|>=delta*2^ell, M>=v, and ell-C_G,delta*M
  tends to infinity, the reading of uniform X in I with X=c modulo 3^M
  (also with either fixed parity) converges uniformly to the uniform law on
  {g:gN=u^ell t^(-x), x=c modulo 3^v}. This support has r'|N| elements.
  [reading: most significant digit first; padding permitted in the word identity]
status: proved
tier: 0
lean: Collatz.L1221.claim
depends_on: []
created: 2026-10-24T23:53:22Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_proof|_proof]]: The exact arithmetic reader quotient and fixed-length progression law for arbitrary finite digit groups. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** The finite group and Fourier arguments are given directly; no Collatz claim is a premise.

## Standing and scope

Proved, tier 0, author-recorded. The declaration named in the `lean:` field,
`Collatz.L1221.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded and no independent
acceptance is asserted.
This is not a proof or refutation of YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/joint_configurations/evidence/_index|evidence account gives finite coverage and limitations]].
The asymptotic assertion rests on the proof, not on finite samples.

## Roadmap

The stated conditional or scoped result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier states the remaining endpoint, boundary, wall-supply and certificate gaps]].
