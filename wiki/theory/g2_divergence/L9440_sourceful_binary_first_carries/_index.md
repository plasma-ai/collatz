---
name: theory/g2_divergence/L9440_sourceful_binary_first_carries
title: "Sourceful small-coordinate relations can leave the seed zero line"
desc: "Literal positive shortcut macro histories exhibit sourceful equal-mass zero relations with a nonzero next defect, including a fixed witness with every coefficient below 128."
tags: []
sources: []
id: L9440
statement: |
  Put P=243,Q=128,D=115 and consider legal positive integer macro
  histories in y=107 modulo D, with s_n in {0,1} and
  Q y_(n+1)=P y_n-D s_n.
  If three macros are legal and s_0 differs from s_1, put
  a_i=(y_i-s_i)/Q for i=0,1 and gamma=(a_1,-a_0-a_1,a_0).
  Then gamma is primitive, has zero coefficient sum,
  sum gamma_i y_i=0, Q^2 gamma(P/Q)=D(s_1-s_0) is nonzero,
  and sum gamma_i y_(i+1) is nonzero.
  There also exists such a sourceful first-carry relation on one
  48-macro original history with sum gamma_i=0,
  max |gamma_i|=86, positive mass 805, and defects
  N_0=0, X_0=256, N_1=-230, where
  N_r=sum gamma_i y_(i+r) and X_0=sum gamma_i s_i.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Sourceful small-coordinate relations can leave the seed zero line

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9440_sourceful_binary_first_carries/_proof|_proof]]: Literal positive shortcut macro histories exhibit sourceful equal-mass zero relations with a nonzero next defect, including a fixed witness with every coefficient below 128.

***

**Standing.** Author-recorded proof, tier 0. No independent review or proof
of L528 is asserted.

Put P=243,Q=128,D=115 and consider legal positive integer macro
histories in y=107 modulo D, with s_n in {0,1} and
Q y_(n+1)=P y_n-D s_n.
If three macros are legal and s_0 differs from s_1, put
a_i=(y_i-s_i)/Q for i=0,1 and gamma=(a_1,-a_0-a_1,a_0).
Then gamma is primitive, has zero coefficient sum,
sum gamma_i y_i=0, Q^2 gamma(P/Q)=D(s_1-s_0) is nonzero,
and sum gamma_i y_(i+1) is nonzero.
There also exists such a sourceful first-carry relation on one
48-macro original history with sum gamma_i=0,
max |gamma_i|=86, positive mass 805, and defects
N_0=0, X_0=256, N_1=-230, where
N_r=sum gamma_i y_(i+r) and X_0=sum gamma_i s_i.

The [proof](_proof.md) gives the argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|integer-defect route]] explains its role and remaining
selection gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/_index|evidence owner]] replays the
finite original-source witnesses and exact arithmetic. From the repository
root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py`.
These checks do not certify the infinite deductions.

## Roadmap

The counterexamples are complete at author standing. A restriction on the actual first defect of a selected growing family remains open.
