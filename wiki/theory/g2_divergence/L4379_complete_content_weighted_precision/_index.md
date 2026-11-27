---
name: theory/g2_divergence/L4379_complete_content_weighted_precision
title: "Complete content and weighted precision without repetition"
desc: "The exact primitive ratio retains its odd cofactor; one original pd bank has 23 weighted divisibility bits while every pair agrees for at most two bits."
tags: []
sources: []
id: L4379
statement: |
  Let z>=1, T>=0 and A,B,N be integers with Az+B=2^T N!=0.
  Write gcd(A,B)=2^e h with h odd, s=A/2^T,
  kappa=|N|/(2^v_2(N) h), and (a,b)=(A,B)/gcd(A,B).
  Then kappa is a positive odd integer, h is the odd part of gcd(A,N), and
  2^v_2(az+b)/(|a|+|b|)=|N|/[kappa(|s|+|N-zs|)]<=z/kappa.
  For the positive shortcut Collatz seed x_0=1980976057694848447,
  the original global pd times (93,100,104), with coefficients (1,-2,1),
  give a nonzero weighted sum of z_t=x_t+1 of valuation 23, while the
  largest pairwise common future parity-prefix length is two. The complete
  source is nonzero, its full gcd is one, and its primitive precision is 127.
  Thus weighted precision need not be supplied by a common future word.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:09Z
---

# Complete content and weighted precision without repetition

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4379_complete_content_weighted_precision/_proof|_proof]]: The exact primitive ratio retains its odd cofactor; one original pd bank has 23 weighted divisibility bits while every pair agrees for at most two bits.

***

**Standing.** Author-recorded proof, tier 0.
No independent verification or Lean warrant is claimed. This does not settle L528.



The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The cofactor identity and literal counterexamples are complete at author standing. A selected-height supplier using original H2 arithmetic remains open.
