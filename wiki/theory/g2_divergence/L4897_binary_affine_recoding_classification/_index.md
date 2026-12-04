---
name: theory/g2_divergence/L4897_binary_affine_recoding_classification
title: "Classification of finite-lookahead affine recodings"
desc: "Every universally valid finite-lookahead affine rule is a constant, shift or negative reflection; nonlinear and infinite-only rules remain outside the claim."
tags: []
sources: []
id: L4897
statement: |
  Put p=243,q=128,R=115 and consider qz_(k+1)=p z_k+R e_k,
  e_k in {0,1}, with positive ordinary z_k=106 mod115.
  Fix h>=0. For each next h-symbol word w choose rational A_w,G_w.
  Suppose Y_k=A_w z_k+G_w is integral and satisfies
  qY_(k+1)=pY_k+R eta_k, eta_k in {0,1}, on every finite
  ordinary legal input with h+1 symbols available. Then the rule
  is identically one of 0, -1, z_(k+s), -z_(k+s)-1, 0<=s<=h.
  In particular no rule in this class always gives a strictly
  smaller positive ordinary source.
status: proved
tier: 0
depends_on: [L4895]
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:23:11Z
---

# Classification of finite-lookahead affine recodings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4897_binary_affine_recoding_classification/_proof|_proof]]: Every universally valid finite-lookahead affine rule is a constant, shift or negative reflection; nonlinear and infinite-only rules remain outside the claim.

***

**Standing.** Author-recorded, tier 0; no independent review or
formal verification is claimed. The [proof](_proof.md) gives the full
argument. Every universally valid finite-lookahead affine rule is a constant, shift or negative reflection; nonlinear and infinite-only rules remain outside the claim.

**Dependency role.**
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895 supplies the binary block convention and ordinary-source cylinder interface]].
The algebraic arguments are written
out here; no aperiodic exclusion premise is used.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/_index|The fixed-source research sketch]]
identifies the missing all-depth integrality step. This claim restricts a
specified proposed mechanism; it proves neither GE_bin nor L528.

## How to verify

Read the proof and run the shared exact evidence:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py

The evidence replays finite ordinary witnesses and exact rational
identities. The quantified conclusions rely on the written proof, not on
extending the finite tests.
