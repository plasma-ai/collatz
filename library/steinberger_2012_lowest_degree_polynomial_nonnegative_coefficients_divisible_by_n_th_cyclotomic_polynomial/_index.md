---
name: steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial
title: "Steinberger (2012): The lowest-degree polynomial with nonnegative coefficients divisible by the n-th cyclotomic polynomial"
desc: |
  The lowest-degree nonzero polynomial with nonnegative coefficients divisible
  by Phi_n is 1 + x^(n/p) + ... + x^((p-1)n/p), p the least prime factor of
  n, when n is even, a prime power, or 2/p > 1/q_1 + ... + 1/q_k, proved by
  zero-sum array certificates. A speculative possible technique for G0's
  positive cycle sums against the cyclotomic factors of 2^A - 3^K.
tags: []
sources: []
license: unstated
created: 2026-09-18T02:43:17Z
updated: 2026-10-08T17:21:06Z
---

# Steinberger (2012): The lowest-degree polynomial with nonnegative coefficients divisible by the n-th cyclotomic polynomial

[[_index|..]]

[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/lemma_1|lemma_1]]: For squarefree n, Conjecture 1 holds exactly when some vector orthogonal to
every coefficient vector divisible by Phi_n is positive on the indices
below n - n/p that are not multiples of n/p and zero on every multiple of n/p; by
the Chinese remainder theorem such vectors are the zero-sum arrays.

[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_1|theorem_1]]: Steinberger's main theorem: when n is even, a prime power, or satisfies
2/p > 1/q_1 + ... + 1/q_k, the lowest-degree monic polynomial with
nonnegative coefficients divisible by Phi_n(x) is 1 + x^{n/p} + ... +
x^{(p-1)n/p}, with p the least prime factor of n.

[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_2|theorem_2]]: For positive rationals P > Q_1, ..., Q_k with 2P > Q_1 + ... + Q_k and any
real h, there is a zero-sum function on the integer lattice that, with
z = (Q_1, ..., Q_k), is constant on each level set of <x,z>, positive on
the band h - P < <x,z> < h, negative on the band h < <x,z> < h + P and
zero elsewhere.

***

John P. Steinberger, "The Lowest-Degree Polynomial with Nonnegative Coefficients Divisible by the $n$-th Cyclotomic Polynomial," The Electronic Journal of Combinatorics, 19(4), P1, 2012. https://doi.org/10.37236/2755

**Edition read.** The copy read for this card is the journal's PDF of the
article. No notice is printed in it; the journal's article page
(https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i4p1, read
2026-10-02) and its About page
(https://www.combinatorics.org/ojs/index.php/eljc/about, read 2026-10-02) show
no copyright or license statement, the About page saying only that the journal
leaves copyright with authors; the term is unstated.

Read status: claims checked for Conjecture 1 (p. 2), Theorem 1 (p. 3),
Lemma 1 and Proposition 1 (p. 5), Lemma 2 (p. 6), Problem 1 (p. 15),
Theorem 2 (p. 16) and Corollary 1 (p. 18), read clause by clause on the page
images of the journal PDF, whose page numbers are the printed ones (pp. 1--18);
the proofs of Proposition 1 and Lemma 1 followed, those of Theorems 1 and 2
in outline. Nothing here is independently reviewed. Result pages:
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_1|theorem_1]],
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/lemma_1|lemma_1]]
and
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_2|theorem_2]].

## Research digest

The paper asks for the least degree of a nonzero polynomial with nonnegative
coefficients divisible by \(\Phi_n\), and conjectures (Conjecture 1, p. 2)
that it is \((p-1)n/p\), attained only by multiples of
\(1+x^{n/p}+\cdots+x^{(p-1)n/p}\), with \(p\) the least prime factor of
\(n\); the author doubts the conjecture in general.  It translates the
problem to multidimensional cyclotomic arrays: fibers represent prime cycles,
and dual zero-sum arrays provide linear-programming certificates (Lemma 1,
p. 5).  The main theorem (Theorem 1, p. 3) proves the conjecture when \(n\)
is even, a prime power, or satisfies
\(2/p>1/q_1+\cdots+1/q_k\) over the other prime factors \(q_i\); the
smallest \(n\) it does not cover is \(46189=11\cdot13\cdot17\cdot19\).

The result is about nonnegative multiples, not arbitrary signed relations,
and the paper itself explains where the certificate geometry becomes too thin
in higher dimensions (p. 14).

**Results.**

- [[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_1|Theorem 1]]
  (p. 3), with Conjecture 1 (p. 2): the conjecture holds for even \(n\),
  prime powers, and \(2/p>1/q_1+\cdots+1/q_k\).
- [[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/lemma_1|Lemma 1]]
  (p. 5), with Lemma 2 (p. 6): the certificate criterion for squarefree
  \(n\).
- [[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_2|Theorem 2]]
  (p. 16), with Problem 1 (p. 15): the lattice zero-sum construction when
  \(2P>Q_1+\cdots+Q_k\).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A speculative possible technique for G0, not a consumed result.
The numerator of
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle equation]],
x_0 (2^n - 3^k) = sum_i 3^(k-i) 2^(q_i), is a sum with positive
coefficients, and the divisor-lattice wall of
[[../wiki/theory/g0_cycles/_index|the g0_cycles chapter]] studies the
arithmetic of the denominator, whose cyclotomic factorization along window
rays, D(g) = prod over d dividing g of Phi_d(X, Y), is clause (i) of
[[../wiki/theory/g0_cycles/L80_primitive_part_effectivity/_index|L80]].
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/theorem_1|Theorem 1]]
and
[[steinberger_2012_lowest_degree_polynomial_nonnegative_coefficients_divisible_by_n_th_cyclotomic_polynomial/lemma_1|Lemma 1]]
constrain which polynomials with nonnegative coefficients a cyclotomic
polynomial divides, that is, which vanishing sums of n-th roots of unity with
nonnegative coefficients exist. A transfer to the cycle equation would need a
reading of its numerator as such a sum or polynomial, which no page of the
corpus records and the paper does not supply; the paper proves nothing about
the Collatz map or 2^n - 3^k, and no claim consumes it.
