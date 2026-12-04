---
name: theory/g2_divergence/L4984_p5_bilateral_periodic_precision
title: 'Guarded bilateral periodic precision'
desc: |
  Periodic rotations retain both places of divisibility and the terminal guard.
tags: []
sources: []
id: L4984
statement: |
  Let f_d(z)=(3^d z+2^d)/2^(d+1) for d in {2,3} and V a nonempty
  word, with its composition f_V(z)=(3^k z+c)/2^L,
  Delta=3^k-2^L and rho=-c/Delta. Let z>=4 be an ordinary integer
  with actual forward and backward windows that match the right and left
  halves of V-periodic symbols, with V starting at z's phase. Write L_F for the forward
  cost and k_P for the backward odd count. Then N=Delta*z+c is a positive
  integer, v_2(N)>=L_F, v_3(N)>=k_P, and N<3^k(z+4). If the actual
  forward endpoint lies in D={z>=4:v_2(z) in {2,3}}, then v_2(N)>=L_F+2
  and 4*2^L_F*3^k_P<=N. No primitivity of V is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Guarded bilateral periodic precision

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4984_p5_bilateral_periodic_precision/_proof|_proof]]: Both endpoint identities preserve the periodic phase and the ordinary integer norm.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted. The [proof](_proof.md) establishes only the stated scope.

## Roadmap

The proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|The arithmetic-precision sketch keeps the full P5 count and fixed-source H2 supplier separate from these scoped results]].

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
