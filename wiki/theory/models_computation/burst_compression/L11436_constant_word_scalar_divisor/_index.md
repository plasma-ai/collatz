---
name: theory/models_computation/burst_compression/L11436_constant_word_scalar_divisor
title: The constant-word divisor of raw scalar lifts
desc: A universal Vandermonde factor makes raw scalar gluing too costly and admits a tested integral
  polynomial repair.
tags: []
sources: []
id: L11436
statement: For the zero binary word, every maximal minor of A_ik(Y)=Y^binom(i-k,2), after removal
  of any common monomial factor, is divisible in Z[Y] by G_n(Y)=product_(j=1)^(n-1)(1-Y^j)^(n-j),
  of degree n(n^2-1)/6. Every complete raw monomial-normalized scalar lift at q=8/9 is therefore
  divisible by N_n=product_(j=1)^(n-1)(9^j-8^j)^(n-j). Its base-two logarithm is (log2 9)n(n^2-1)/6+O(n),
  so raw scalar gluing cannot uniformly satisfy the quadratic allowance R_n. Dividing the actual
  polynomial factor before gluing repairs the retained zero-word windows n=12,24,36, giving J_L=Lambda
  at L=243,1458,3915 and paid specified-odd images.
status: proved
tier: 0
depends_on:
- L11433
created: '2026-10-29T11:17:03Z'
updated: 2026-10-29T11:24:46Z
---

# The constant-word divisor of raw scalar lifts

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11436_constant_word_scalar_divisor/_proof|_proof]]: The complete argument, its exact finite inputs where needed, and its scope.

***

For the zero binary word, every maximal minor of A_ik(Y)=Y^binom(i-k,2), after removal of any common monomial factor, is divisible in Z[Y] by G_n(Y)=product_(j=1)^(n-1)(1-Y^j)^(n-j), of degree n(n^2-1)/6. Every complete raw monomial-normalized scalar lift at q=8/9 is therefore divisible by N_n=product_(j=1)^(n-1)(9^j-8^j)^(n-j). Its base-two logarithm is (log2 9)n(n^2-1)/6+O(n), so raw scalar gluing cannot uniformly satisfy the quadratic allowance R_n. Dividing the actual polynomial factor before gluing repairs the retained zero-word windows n=12,24,36, giving J_L=Lambda at L=243,1458,3915 and paid specified-odd images.

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11436_constant_word_scalar_divisor/_proof|proof]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/_index|exact finite evidence]] retain the stated costs and scope. No independent or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433 constructs integral polynomial preimages of the complete scalar gcd]].

## Roadmap

The raw obstruction and the three tested repairs are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/remaining_gap|The remaining supplier]] must combine certified polynomial division with a bound on the actual odd image.
