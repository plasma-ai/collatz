---
name: theory/g2_divergence/L9443_bounded_box_source_injectivity
title: "Source-preserving repairs cannot stay in a narrow coefficient box"
desc: "Evaluation at P/Q is injective on integer coefficient boxes of radius B with 2B<Q; a local source-null correction has an explicit mass cost."
tags: []
sources: []
id: L9443
statement: |
  Let P>Q>=2 be coprime and B>=0 with 2B<Q. Evaluation at P/Q
  is injective on all finite integer polynomials with every
  coefficient of absolute value at most B, allowing arbitrary
  finite support. Separately, if a finite integer polynomial
  gamma has zero coefficient
  sum, positive mass k and coefficient bound B, then for any
  integer j and i>=0 the zero-sum polynomial
  eta=gamma+j X^i(QX-P)(X-1) has positive mass at least
  k+|j|(P+Q)-3B; this second conclusion does not need 2B<Q.
  In a binary recurrence its added term evaluates on the
  states as j(P-Q)(s_i-s_(i+1)).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Source-preserving repairs cannot stay in a narrow coefficient box

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9443_bounded_box_source_injectivity/_proof|_proof]]: Evaluation at P/Q is injective on integer coefficient boxes of radius B with 2B<Q; a local source-null correction has an explicit mass cost.

***

**Standing.** Author-recorded proof, tier 0. No independent review or proof
of L528 is asserted.

Let P>Q>=2 be coprime and B>=0 with 2B<Q. Evaluation at P/Q
is injective on all finite integer polynomials with every
coefficient of absolute value at most B, allowing arbitrary
finite support. Separately, if a finite integer polynomial
gamma has zero coefficient
sum, positive mass k and coefficient bound B, then for any
integer j and i>=0 the zero-sum polynomial
eta=gamma+j X^i(QX-P)(X-1) has positive mass at least
k+|j|(P+Q)-3B; this second conclusion does not need 2B<Q.
In a binary recurrence its added term evaluates on the
states as j(P-Q)(s_i-s_(i+1)).

The [proof](_proof.md) gives the argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|integer-defect route]] explains its role and remaining
selection gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/_index|evidence owner]] replays the
finite original-source witnesses and exact arithmetic. From the repository
root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py`.
These checks do not certify the infinite deductions.

## Roadmap

The box and local-cost statements are complete at author standing. Source-changing joint targets and larger paid supports remain outside these obstructions.
