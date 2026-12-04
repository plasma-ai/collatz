---
name: theory/models_computation/unit_return_trace/L8146_strip_word_certificate
title: "Exact strip counts and a width-two limitation"
desc: "Exact strip counts and a width-two limitation."
id: "L8146"
statement: "For s=log_2(3), let N(l,w) count positive integer exponent words of length l whose walk js-prefix_sum has range at most w. For each (w,mu) in {(17/16,14),(9/8,8),(5/4,5),(11/8,4),(3/2,3),(7/4,2)}, the specified rational-grid dynamic program gives integers U_512,K with N(l,w)<=K*U_512^(l/512) for every l>=0 and U_512^mu<3^512. Also liminf N(l,2)^(1/l)>=3^(2-s)*2^(2s-3), whose base-three logarithm exceeds 1/2."
status: "proved"
depends_on: ["L8145"]
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Exact strip counts and a width-two limitation

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8146_strip_word_certificate/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

For s=log_2(3), let N(l,w) count positive integer exponent words of length l whose walk js-prefix_sum has range at most w. For each (w,mu) in {(17/16,14),(9/8,8),(5/4,5),(11/8,4),(3/2,3),(7/4,2)}, the specified rational-grid dynamic program gives integers U_512,K with N(l,w)<=K*U_512^(l/512) for every l>=0 and U_512^mu<3^512. Also liminf N(l,2)^(1/l)>=3^(2-s)*2^(2s-3), whose base-three logarithm exceeds 1/2.

The upper bounds are finite exact certificates with an all-length
submultiplicative consequence. The lower bound limits only the scalar
combination of strip entropy with a one-sided approximation exponent.

**Dependency role.** [[theory/models_computation/unit_return_trace/L8145_phase_height_separation/_index|The phase-count inequality supplies the conditional cycle application; the strip-count theorem itself is independent of it]].

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
