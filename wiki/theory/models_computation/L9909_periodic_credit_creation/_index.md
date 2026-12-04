---
name: theory/models_computation/L9909_periodic_credit_creation
title: "Fixed period credit creates an unpaid native jump"
desc: "A compatible root edge creates arbitrarily much periodic valuation credit, defeating every positive fixed-period correction."
tags: []
sources: []
id: "L9909"
statement: "In the partial map 128t'=243t-d, d in {8,9}, let s(t), B(t), r(t) be its actual inverse root, depth and switch count, and let R(t)=bitlen(t^100)-200B(t)+105r(t). For every fixed positive integers K,c and every function g from positive integers to nonnegative integers, the natural function [R(t)+g(s(t))+c F_K(t)]_+, with F_K as in L9908, fails strict descent. There is an actual root edge s->t with strictly increasing values, realized by prescribing the word 9 followed by N copies of 8 for any integer N>K+200/c and taking a positive lift with no predecessor. No global root-credit floor or block exclusion is refuted."
status: "proved"
tier: 0
depends_on: ["L9908", "L9907"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Fixed period credit creates an unpaid native jump

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9909_periodic_credit_creation/_proof|_proof]]: A compatible root edge creates arbitrarily much periodic valuation credit, defeating every positive fixed-period correction.

***

**Statement.** In the partial map 128t'=243t-d, d in {8,9}, let s(t), B(t), r(t) be its actual inverse root, depth and switch count, and let R(t)=bitlen(t^100)-200B(t)+105r(t). For every fixed positive integers K,c and every function g from positive integers to nonnegative integers, the natural function [R(t)+g(s(t))+c F_K(t)]_+, with F_K as in L9908, fails strict descent. There is an actual root edge s->t with strictly increasing values, realized by prescribing the word 9 followed by N copies of 8 for any integer N>K+200/c and taking a positive lift with no predecessor. No global root-credit floor or block exclusion is refuted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent examination or Lean verification. The stated scope
does not establish a global Collatz rank.

**Dependency roles.** [[theory/models_computation/L9908_periodic_prefix_valuation/_index|L9908 identifies periodic credit with literal prefix agreement]]; [[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies the total inverse-history clock]].

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py --part template_credit`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|evidence contract specifies the finite coverage and exact retained inputs]].

## Roadmap

The stated result is closed at author standing. Its role and the remaining
payment obligations are in the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|inverse-history research sketch]].
