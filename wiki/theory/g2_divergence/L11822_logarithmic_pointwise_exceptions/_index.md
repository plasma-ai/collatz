---
name: theory/g2_divergence/L11822_logarithmic_pointwise_exceptions
title: "Exceptional bounded-offset returns and eventual identities"
desc: "Ordinary reciprocal estimates bound exceptional bounded-offset returns quantitatively; the existing finite-prefix reciprocal bound makes all sufficiently late hit intervals affine identities."
tags: []
sources: []
id: "L11822"
statement: "For positive shortcut Collatz, let x_t=T^t(n) and y_t=T^t(m) be two divergent positive integer orbits. Suppose cofinal synchronous hits satisfy x_(t_j)-2y_(t_j)=c_j with integer |c_j|<=R, R>=1. Choose a_0 after both first odd steps and an integer H_0>2R such that both tails stay at least H_0. Put g_0=H_0-1 and epsilon_0=log(3)-log((H_0+R)/(H_0-R)). If J(T) counts consecutive-hit intervals contained in [a_0,a_0+T] whose two literal words have unequal odd counts, then J(T)*epsilon_0 <= 2/(3g_0)+(2/9)*log(1+3T/g_0). All other hit intervals give half-affine identities, with no gap bound assumed. Individually, an exceptional interval of length L after both first odd steps, staying at least an integer H>2R, obeys L >= ((H-1)/3)*(exp(9*epsilon-3/(H-1))-1), where epsilon=log(3)-log((H+R)/(H-R)). Moreover, the existing L6000 finite-prefix reciprocal bound implies that only finitely many exceptional intervals occur: every sufficiently late hit interval is an affine identity, without a gap bound. These conditional conclusions do not acquire hits, bound full output depth, or supply arbitrary-H2 coverage."
status: "proved"
tier: 0
depends_on: ["L6000"]
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T18:41:09Z
---

# Exceptional bounded-offset returns and eventual identities

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11822_logarithmic_pointwise_exceptions/_proof|_proof]]: Ordinary correction estimates give quantitative bounds; the existing L6000 finite-prefix reciprocal bound forces eventual affine identities without bounded hit gaps.

[[theory/g2_divergence/L11822_logarithmic_pointwise_exceptions/evidence/_index|evidence/]]: A local entry point for exact witnesses and finite checks, with the infinite scope supplied by the mathematical proof.

***

**Statement.** For positive shortcut Collatz, let x_t=T^t(n) and y_t=T^t(m) be two divergent positive integer orbits. Suppose cofinal synchronous hits satisfy x_(t_j)-2y_(t_j)=c_j with integer |c_j|<=R, R>=1. Choose a_0 after both first odd steps and an integer H_0>2R such that both tails stay at least H_0. Put g_0=H_0-1 and epsilon_0=log(3)-log((H_0+R)/(H_0-R)). If J(T) counts consecutive-hit intervals contained in [a_0,a_0+T] whose two literal words have unequal odd counts, then J(T)*epsilon_0 <= 2/(3g_0)+(2/9)*log(1+3T/g_0). All other hit intervals give half-affine identities, with no gap bound assumed. Individually, an exceptional interval of length L after both first odd steps, staying at least an integer H>2R, obeys L >= ((H-1)/3)*(exp(9*epsilon-3/(H-1))-1), where epsilon=log(3)-log((H+R)/(H-R)). Moreover, the existing L6000 finite-prefix reciprocal bound implies that only finitely many exceptional intervals occur: every sufficiently late hit interval is an affine identity, without a gap bound. These conditional conclusions do not acquire hits, bound full output depth, or supply arbitrary-H2 coverage.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md) supplies the stated scope. No independent review or formal verification is claimed. L528 remains open.

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies summable reciprocal tails]], which turn the exact correction identity into eventual constancy of the integer odd-count difference. This composition remains at author standing.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/_index|The pointwise-return sketch]] separates this result from unchanged-source acquisition and the complete output-envelope obligation.

## Roadmap

The stated result is proved at author standing. The missing ordinary-source implications remain explicit in the linked research.

## How to verify

Read the proof and run the [[theory/g2_divergence/L11822_logarithmic_pointwise_exceptions/evidence/_index|scoped exact evidence]]:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11822_logarithmic_pointwise_exceptions/evidence/main.py
```
