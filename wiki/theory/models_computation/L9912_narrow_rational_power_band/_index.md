---
name: theory/models_computation/L9912_narrow_rational_power_band
title: "A narrower rational-power band is empty"
desc: "An elementary run argument excludes the symmetric band below 1 divided by p times one plus (q/p)^2."
tags: []
sources: []
id: "L9912"
statement: "Let 1<q<p be coprime integers, a=q/p, and 0<c<1/(1+a^2). There is no real eta>0 such that the distance from eta(p/q)^j to the nearest integer is at most c/p for every sufficiently large integer j. In particular the symmetric closed band of total width 1.5/243 is excluded for p/q=243/128. This is a self-contained bound, with no novelty or optimality assertion and no implication that native block paths enter this narrower band."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# A narrower rational-power band is empty

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9912_narrow_rational_power_band/_proof|_proof]]: An elementary run argument excludes the symmetric band below 1 divided by p times one plus (q/p)^2.

***

**Statement.** Let 1<q<p be coprime integers, a=q/p, and 0<c<1/(1+a^2). There is no real eta>0 such that the distance from eta(p/q)^j to the nearest integer is at most c/p for every sufficiently large integer j. In particular the symmetric closed band of total width 1.5/243 is excluded for p/q=243/128. This is a self-contained bound, with no novelty or optimality assertion and no implication that native block paths enter this narrower band.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent examination or Lean verification. The stated scope
does not establish a global Collatz rank.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py --part joint_domains`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|evidence contract specifies the finite coverage and exact retained inputs]].

## Roadmap

The stated result is closed at author standing. Its role and the remaining
payment obligations are in the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|inverse-history research sketch]].
