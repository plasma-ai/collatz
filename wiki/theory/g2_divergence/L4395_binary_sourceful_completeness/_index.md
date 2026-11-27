---
name: theory/g2_divergence/L4395_binary_sourceful_completeness
title: Sourceful binary window completeness and its zero-line alternative
desc: "Elementary pigeonholing and integral source-factor descent produce short binary window forms with a linear guaranteed surplus margin, while rational seeds retain the exact zero-line alternative."
tags: []
sources: []
id: L4395
statement: |
  Put P=243, Q=128, lambda=P/Q. For every infinite binary tape s,
  let zeta=-sum_(i>=0)(172-36s_i)Q^i/P^(i+1) in Z_2 and let zeta_i
  be its successive macro states. For every integer m>=3 there are
  j in [0,2m], a nonzero integer vector gamma of degree T<=2m-j,
  and an integer t such that sum_i gamma_i s_(i+r)=t for 0<=r<m+j.
  The complete affine form A zeta+B=Q^T[115 sum_i gamma_i zeta_i
  +172 sum_i gamma_i-36t] has A!=0. If g=gcd(A,B), a=A/g, b=B/g
  and M=7(T+m+j)-v_2(g), then 2^M divides a zeta+b in Z_2 and
  M-log_2(|a|+|b|)>5.1499m-log_2(2m+1)-10. All relations use
  only the first 3m tape letters. In particular an irrational zeta
  has nonzero primitive forms of unbounded surplus. For rational
  zeta the form may instead be its exact zero line. No dominant-last
  coefficient or prescribed terminal index is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:10:00Z
updated: 2026-10-27T14:34:08Z
---

# Sourceful binary window completeness and its zero-line alternative

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4395_binary_sourceful_completeness/_proof|_proof]]: Exact affine height, corrected defect valuation and a binomial bound for repeated source division give completeness without a lattice-height import.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
uses an elementary box argument and integral polynomial division.
It imports no unverified lattice-height theorem.

The result concerns all constant-window relations. It does not prove
the prescribed dominant-last completion, exclude an infinite positive
integer binary orbit, or extract binary macros from arbitrary H2.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_completion|The binary analysis records those distinctions and the retained failures]].

**How to verify.** Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence includes exact surplus, descent, valuation and zero-line controls]].
The universal conclusion follows from the written proof, not those samples.

## Roadmap

The stated completeness is complete at author standing. Excluding the
zero-line alternative at a fixed positive integer remains open; a
source coefficient alone does not exclude it.
