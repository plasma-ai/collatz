---
name: theory/models_computation/L5461_one_block_concentration_failure
desc: "Primitive one-block Collatz words have exponentially small point and unit-scale concentration, including after adjoining their block quotient."
tags: []
sources: []
id: L5461
statement: |
  Let K>=2, e>=2, A=K-1+e and D=2^A-3^K>0. For the odd
  3x+1 word (1^(K-1),e), let x_0,...,x_(K-1) be its rational
  rotations and a=(x_0+1)/2^K its one block quotient. For independent
  uniform signs, the maximal point mass of the signed sum on either
  the rotation list or the extended list is at most (K+1)/2^K.
  More generally, for independent coefficients taking 0 with probability
  1-mu and each of -1,1 with probability mu/2, where 0<mu<=1,
  maximal point mass is at most (2K+1)*max(1-mu,mu/2)^K on either
  list. If x_0>1, every open interval of length two contains signed-sum
  probability at most 2^(-ceil(K/2)), again for either list. There are
  infinitely many K and choices A=ceil(K*log_2(3)), e=A-K+1 for which
  2^A/3^K<3/2 and x_0>1; these words are primitive and all rotations
  exceed one. Thus no uniform inverse-polynomial lower bound on point
  concentration, or on signed-sum concentration at physical radius one,
  follows from positive primitive Collatz-word recurrence alone, even
  on the extended list. This is not a counterexample to a premise
  restricted to integer cycles or to a residual/concentration dichotomy.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# theory/models_computation/L5461_one_block_concentration_failure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5461_one_block_concentration_failure/_proof|_proof]]: Fixed-sum injectivity and a separated geometric subsequence give the concentration bounds; exponent increments give an infinite positive subfamily.

***

The [proof](_proof.md) exhibits an infinite obstruction to the input of
a direct inverse Littlewood–Offord import. It uses elementary geometric
coordinates, injectivity at fixed coefficient sum, and a separated
subsequence. It does not use an inverse theorem or assert that such
methods cannot contribute to another argument.

**Standing.** Author-recorded, tier 0. No independent examination or Lean
proof is claimed.

[[research/models_computation/odd_coset_residuals/_index|The theorem-interface analysis]]
explains which direct concentration premise this refutes and which
dichotomy remains open. The family itself is within
[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_index|L1060's existing one-block residual calibration]];
that exclusion is context, not a premise of this proof.

The shared [first-test evidence](../../../research/models_computation/odd_coset_residuals/evidence/_index.md)
checks all selected one-block words with $2\le K\le14$, the two
concentration bounds, and fixed-cardinality injectivity. Those finite
checks do not prove the infinite statement.

## Roadmap

The stated concentration obstruction is proved. The linked research keeps
the integer-only premise and the constructive concentration dichotomy open.
