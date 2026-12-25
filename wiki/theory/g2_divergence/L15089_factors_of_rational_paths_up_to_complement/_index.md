---
name: theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement
desc: |
  Counting only one of each complementary pair still
  gives a linear lower bound at any fixed proportion
  of the length of a rational-base path.
tags: []
sources: []
id: L15089
statement: |
  Use positive rational-base paths of L15088 at fixed
  p,q and the finite-place rational Subspace Theorem.
  Put c=log_p q, H=log_p(h_0+1). Count distinct length-k
  factors of the n digits up to complementation as P_n(k).
  For k/n tending to any fixed alpha in (0,1),
  P_n(k)>=min(n-k+1,cn-H)-o(n) as n tends to infinity.
  If a class occurs twice P_n(k)>=cn-H-o(n). For every
  infinite positive path the number of length-k classes
  divided by k tends to infinity.
  [map: positive rational-base paths]
status: proved
tier: 0
depends_on: [L14402, L15088]
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_proof|_proof]]: Partition the transition word by first occurrences.
In the centered height coordinate, complementary
pieces reuse a generator with the other sign.

***

**The count lower bound survives complementation.**

## Statement

Let $p>q\ge2$ be fixed and coprime. Use the positive
integer paths in
[[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]].
For each $n$ take a path of length $n$ and set
$c=\log_p q$, $H=\log_p(h_0+1)$. A factor is a
contiguous subword. Write $P_n(k)$ for the number of
distinct length-$k$ factors in the $n$ digits after
identifying each factor with its complement.
If $k/n\to\alpha\in(0,1)$, then
$$
 P_n(k)\ge\min(n-k+1,cn-H)-o(n).
$$
Along any sequence with a repeated class the lower
bound is $cn-H-o(n)$. For an infinite positive path,
the number of classes of length $k$ divided by $k$
tends to infinity.

## Standing

Use the finite-place rational Subspace Theorem through
the proposition `separation_lemmas_several_primes` of
`paper/parts/p07_machinery/separation_lemmas.tex`.
The threshold in the asymptotic estimate is ineffective.

## How to verify

See `ratio_factor_profile` in
`paper/parts/p05_non_reaching_orbits/two_block_words.tex`.
The cut on the transitions discards one final digit.
The proposition needs only one copy of each generator.

## Roadmap

At $9/8$ the coefficient $c$ exceeds $0.94$. The height
term must stay in a finite bound. Starting at $q^n$
permits $n$ zeros.
