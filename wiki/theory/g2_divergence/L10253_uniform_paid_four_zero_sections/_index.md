---
name: theory/g2_divergence/L10253_uniform_paid_four_zero_sections
title: Uniform paid four-zero sections across growing levels
desc: |
  Uniform paid four-zero sections across growing levels.
tags: []
sources: []
id: L10253
statement: |
  Use shifted shortcut Collatz E(y)=3y/2 for even y and C(y)=(y+1)/2
  for odd y. Suppose an ordinary y>=2 starts with W=(EC)^r(EEC)^2,
  r>=3. Put H=3^(r-3), D=4^(r-3), p=4^r and y=2+2p*ell;
  then H*ell=7 modulo32. For every odd A and integer d with gcd(A,d)=1,
  an explicit integer coefficient row supported in 0,...,2r+2 has
  four evaluated zeros, odd initial leading coefficient, and final form
  Lambda*(A,-2A+2p*d), where Lambda=9H(5+396H*ell) is its full content.
  The original coefficient price is at most
  |A|(25+810H*ell)+H|d|(630+11988H*ell).
  Its first failure is nonzero exactly when A*ell+d is nonzero, and then
  its primitive precision is 2r+1+v2(A*ell+d). Arbitrary continuations
  allow the same row by zero-padding. At an original prefix (a,E,T),
  the full content is Lambda*gamma, gamma=gcd(Aa,AE+2^T*(-2A+2p*d)),
  where gamma divides a. The proof supplies a paid lift of every primitive
  odd-leading original direction at precision at least T+2r+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:52:48Z
---

# Uniform paid four-zero sections across growing levels

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_proof|_proof]]: Explicit all-direction rows, growing-level transport and full original content.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean verification is asserted. The whole L528 supplier remains open.

**How to verify.** Read [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/_index|the exact evidence and retained certificates]].

The argument is self-contained; it uses exact prefix identities and ordinary integrality.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/_index|The paid evaluated-image sketch]]
keeps this representation result separate from useful occurrence and
primitive height on one fixed original integer.

## Roadmap

The stated result is complete at author standing. The research page records
the distinct uniform-image, occurrence and same-source height gaps.
