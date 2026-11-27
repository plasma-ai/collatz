---
name: theory/g2_divergence/L11823_formal_completion_countermodels
title: "Formal limits of two-completion tracking arguments"
desc: "Expanding bounded-run formal tapes can satisfy both half-affine completion identities with persistent mismatches; another bounded-run tape has a growing multiplier but divergent normalized carry and reciprocal sum."
tags: []
sources: []
id: "L11823"
statement: "For positive-three parity word maps there are uncountably many bounded-run input/output tape pairs with fixed offset five, equal odd counts at cofinal synchronous identity boundaries, exponentially growing multipliers, finite real normalized carries satisfying 2*kappa_output=kappa_input+5, and bit-disagreement lower density at least 1/11. Some are non-eventually-periodic. There also exist fixed-offset-five bounded-run pairs with equal odd counts at cofinal identity boundaries, exponentially growing multipliers, finite real carries satisfying the same completion identity, and infinitely many disagreements of density zero. Separately, let A_t be the least nonnegative integer satisfying 3^(A_t+1)>=2^t*(t+3). Its increments form a binary tape with no two consecutive zeros and no six consecutive ones; Lambda_t=3^A_t/2^t lies in [(t+3)/3,t+3), while its normalized carry is Theta(log t). Formal real trajectories started positively grow as Theta(t log t) and have divergent reciprocal sum. All examples are formal tapes; no positive ordinary infinite realization is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T17:19:01Z
---

# Formal limits of two-completion tracking arguments

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11823_formal_completion_countermodels/_proof|_proof]]: Expanding bounded-run formal tapes can satisfy both half-affine completion identities with persistent mismatches; another bounded-run tape has a growing multiplier but divergent normalized carry and reciprocal sum.

[[theory/g2_divergence/L11823_formal_completion_countermodels/evidence/_index|evidence/]]: A local entry point for exact witnesses and finite checks, with the infinite scope supplied by the mathematical proof.

***

**Statement.** For positive-three parity word maps there are uncountably many bounded-run input/output tape pairs with fixed offset five, equal odd counts at cofinal synchronous identity boundaries, exponentially growing multipliers, finite real normalized carries satisfying 2*kappa_output=kappa_input+5, and bit-disagreement lower density at least 1/11. Some are non-eventually-periodic. There also exist fixed-offset-five bounded-run pairs with equal odd counts at cofinal identity boundaries, exponentially growing multipliers, finite real carries satisfying the same completion identity, and infinitely many disagreements of density zero. Separately, let A_t be the least nonnegative integer satisfying 3^(A_t+1)>=2^t*(t+3). Its increments form a binary tape with no two consecutive zeros and no six consecutive ones; Lambda_t=3^A_t/2^t lies in [(t+3)/3,t+3), while its normalized carry is Theta(log t). Formal real trajectories started positively grow as Theta(t log t) and have divergent reciprocal sum. All examples are formal tapes; no positive ordinary infinite realization is asserted.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md) supplies the stated scope. No independent review or formal verification is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/_index|The pointwise-return sketch]] separates this result from unchanged-source acquisition and the complete output-envelope obligation.

## Roadmap

The stated result is proved at author standing. The missing ordinary-source implications remain explicit in the linked research.

## How to verify

Read the proof and run the [[theory/g2_divergence/L11823_formal_completion_countermodels/evidence/_index|scoped exact evidence]]:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11823_formal_completion_countermodels/evidence/main.py
```
