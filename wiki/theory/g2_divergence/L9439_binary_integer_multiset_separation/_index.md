---
name: theory/g2_divergence/L9439_binary_integer_multiset_separation
title: "Finite-budget separation on an integer binary orbit"
desc: "An infinite integral binary recurrence separates every k-multiset of states for k below its denominator, yielding a finite lower bound on the original source."
tags: []
sources: []
id: L9439
statement: |
  Let P>Q>=2 be coprime integers, D=P-Q and lambda=P/Q. Suppose
  y_n are integers, y_0>1, s_n is in {0,1}, and
  Q y_(n+1)=P y_n-D s_n for every n>=0.
  For every 1<=k<Q and T>=1, all sums of exactly k states chosen
  with repetition from y_0,...,y_T are distinct unless their index
  multisets agree. Consequently
  binom(T+k,k)<=1+k(y_T-y_0)/D<=1+k(lambda^T-1)y_0/D.
  For P=243,Q=128, taking k=127,T=141 forces
  y_0>8095283448019367955201255018460398806790.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Finite-budget separation on an integer binary orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9439_binary_integer_multiset_separation/_proof|_proof]]: An infinite integral binary recurrence separates every k-multiset of states for k below its denominator, yielding a finite lower bound on the original source.

***

**Standing.** Author-recorded proof, tier 0. No independent review or proof
of L528 is asserted.

Let P>Q>=2 be coprime integers, D=P-Q and lambda=P/Q. Suppose
y_n are integers, y_0>1, s_n is in {0,1}, and
Q y_(n+1)=P y_n-D s_n for every n>=0.
For every 1<=k<Q and T>=1, all sums of exactly k states chosen
with repetition from y_0,...,y_T are distinct unless their index
multisets agree. Consequently
binom(T+k,k)<=1+k(y_T-y_0)/D<=1+k(lambda^T-1)y_0/D.
For P=243,Q=128, taking k=127,T=141 forces
y_0>8095283448019367955201255018460398806790.

The [proof](_proof.md) gives the argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|integer-defect route]] explains its role and remaining
selection gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/_index|evidence owner]] replays the
finite original-source witnesses and exact arithmetic. From the repository
root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py`.
These checks do not certify the infinite deductions.

## Roadmap

The finite-budget statement is complete at author standing. A growing-budget or actual-defect restriction, and the separate extraction from arbitrary H2, remain open.
