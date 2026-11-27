---
name: theory/models_computation/L5111_no_separated_burst_rank
title: "L5111: no separated rank for two exact burst addresses"
desc: "Positive integer burst witnesses rule out additive separation before and after equal-successor reduction."
tags: []
sources: []
id: L5111
statement: "For positive odd n write n+1=2^k u=2^k 3^s v with u odd and gcd(v,6)=1, and put j=k+s. Let P(n) be the odd integer reached after all consecutive odd shortcut steps (3n+1)/2 and then all consecutive halvings. No function U(n)=F(k)+G(u), and no function U(n)=H(j)+J(v), with arbitrary real-valued component functions on their respective positive integer domains, satisfies U(n)>U(P(n)) for every odd n>1."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# L5111: no separated rank for two exact burst addresses

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5111_no_separated_burst_rank/_proof|_proof]]: Balanced coordinate marginals and two crossing trajectories contradict strict additive descent.

[[theory/models_computation/L5111_no_separated_burst_rank/evidence/_index|evidence/]]: Solver-free replay of two additive-rank cancellation witnesses and the control quotient cycles.

***

## Statement

For positive odd n write n+1=2^k u=2^k 3^s v, with u odd and gcd(v,6)=1,
and set j=k+s. Let P be the complete odd/even burst map. No function of
either form F(k)+G(u) or H(j)+J(v), with arbitrary real-valued component
functions, strictly decreases from n to P(n) for every odd n>1.

The [proof](_proof.md) is author-recorded, tier 0. Two exact finite witnesses
exclude the specified additive classes without regularity, sign, or boundedness
assumptions on the component functions. There is no claim about arbitrary
functions of both coordinates, and no claim of a nontrivial orbit cycle.

## Roadmap

Both separation obstructions are proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|nonlinear descent sketch]]
retains the joint coordinates and an unresolved original-point bound.
[[theory/models_computation/L5112_no_affine_burst_rank/_index|L5112]]
rules out the different repair that makes the slope depend on the unit.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5111_no_separated_burst_rank/evidence/main.py

The deterministic check directly iterates all witness bursts and compares
their integer coordinate marginals. All exact inputs are embedded and no
solver is needed. Expected runtime is a few seconds or less. The
[evidence description](evidence/_index.md) separates finite arithmetic from
the general cancellation proof. No independent tier is claimed.
