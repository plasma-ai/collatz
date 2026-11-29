---
name: theory/g2_divergence/L4396_binary_center_source_identity
title: Two-sided binary minima retain the full prefix source price
desc: "The least legal n-past/n-future center is exactly the n-th image of the least 2n-future source; their normalized growth is equivalent to exclusion of a fixed positive integer binary orbit."
tags: []
sources: []
id: L4396
statement: |
  Put P=243, Q=128, lambda=P/Q and D=115. On positive integers
  y=107 modulo 115, define the partial increasing map
  F(128a+s)=243a+s for s in {0,1}. Let a_L be the least such
  integer admitting L future iterates. Let mu_n be the least such
  integer admitting n past and n future iterates. These minima
  exist and satisfy mu_n=F^n(a_(2n)) and
  a_(2n)-1<mu_n/lambda^n<=a_(2n).
  Exclusion of an infinite positive integer 23/32 shortcut macro
  tape is equivalent to a_L tending to infinity, and to
  mu_n/lambda^n tending to infinity. The two-sided restrictions
  are the full 2n-letter prefix expressed at its middle, not
  an additional independent precision input.
status: proved
tier: 0
lean: Collatz.L4396.claim
depends_on: []
created: 2026-10-27T14:10:00Z
updated: 2026-11-25T01:24:40Z
---

# Two-sided binary minima retain the full prefix source price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4396_binary_center_source_identity/_proof|_proof]]: The original integral residue class, exact past/future cylinders, monotonicity and the bounded full deposit give the center-source identity.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is an elementary order-preserving bijection and an exact deposit bound.
It does not establish growth of these minima. The declaration named in
the `lean:` field, `Collatz.L4396.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence recomputes CRT minima, compares ordinary prefixes and replays literal branches]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_completion|The binary analysis states the stronger tested growth inequality and its missing arithmetic input]].

## Roadmap

The identity is complete at author standing. A lower bound forcing
mu_n/lambda^n to infinity remains open. It would settle the binary
subproblem; no reverse reduction from all H2 is asserted.
