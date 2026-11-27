---
name: theory/g2_divergence/L4301_bivariate_word_content
title: Complete bivariate formal content of a parity word
desc: |
  Cyclotomic factors and grouped zero monomials determine the complete formal gcd before numerical specialization.
tags: []
sources: []
id: L4301
statement: |
  For a binary word of length L and odd count O>=1, set
  A(X,Y)=X^O-Y^L and E(X,Y)=sum over zero positions i of
  Y^i X^(O-O_(i+1)), with positions starting at zero and O_j the
  number of ones before j. Put d=gcd(O,L), o=O/d, l=L/d.
  Write each exponent O-O_(i+1)=q o+r, 0<=r<o, and group terms
  by (r,h) with h=i+q l; let C_(r,h)(T) be the sum of T^q in
  that group. In Q[X,Y], gcd(A,E), monic in X, equals the product
  of homogeneous Phi_m(X^o,Y^l) over m dividing d such that
  Phi_m(T) divides every C_(r,h)(T). For E=0 the product is A.
  Its specialization G(3,2) divides the numerical content, and
  the remaining numerical content is exactly gcd(A(3,2),E(3,2))/abs(G(3,2)).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Complete bivariate formal content of a parity word

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4301_bivariate_word_content/_proof|_proof]]: Author-recorded proof of L4301, including its hypotheses and scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed. L528 remains open.

The ring keeps both bases independent before specialization. It is
distinct from the fixed-level stage ring of
[[theory/g2_divergence/L4005_stage_resultant_content_bound/_index|L4005's resultant calculation]].
Specialization can add numerical factors. The
[[theory/g2_divergence/L4300_exact_concatenation_content/_index|all-prime concatenation formula]]
computes their total content across changing levels; neither result bounds
that residual uniformly.

The [proof](_proof.md) gives the complete argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared exact evidence]] tests the specified finite cases and controls; it does not certify an infinite conclusion by sampling.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The remaining occurrence problem]] concerns one fixed positive integer history.
