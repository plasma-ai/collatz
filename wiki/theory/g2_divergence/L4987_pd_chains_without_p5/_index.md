---
name: theory/g2_divergence/L4987_pd_chains_without_p5
title: 'Arbitrarily long pd chains without a local P5 block'
desc: |
  An ordinary CRT family defeats local P5 extraction and bounded-overlap future charging.
tags: []
sources: []
id: L4987
statement: |
  For each r>=1 set J=5r, K=4r, C=16(81^r-32^r)/49 and m=3K+3.
  Let r_m be the least residue (2+2^m)*3^(-1) modulo 2^(m+1),
  y the least residue (2^J*r_m-C)*3^(-K) modulo 2^(J+m+1), and
  p=(3^K*y+C)/2^J. The ordinary shortcut orbit from y-1 follows r
  depth-four blocks to p-1. Its r+1 block anchors are distinct increasing
  globally pd values of depth at most four. Between the first and last
  anchors there is no terminal-D-guarded P5 block, where D means depth
  two or three. All these pd certificates can use the same following
  cooling segment of length m, so that its first even event belongs to
  r+1 such certificate intervals. The original source depends on r;
  no fixed-source infinite H2 assertion is refuted.
status: proved
tier: 0
depends_on: [L4954]
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Arbitrarily long pd chains without a local P5 block

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4987_pd_chains_without_p5/_proof|_proof]]: An exact terminal congruence supplies global pd guards while every local P5 endpoint guard fails.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted. The [proof](_proof.md) establishes only the stated scope.

**Dependency role.** [[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954 supplies the pd convention and the complete finite-tail estimate used for global certification]].

## Roadmap

The proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|The arithmetic-precision sketch keeps the full P5 count and fixed-source H2 supplier separate from these scoped results]].

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
