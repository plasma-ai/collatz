---
name: beker_2025_most_probable_order_random_permutation
title: "Beker (2025): The most probable order of a random permutation"
desc: |
  Shows the largest probability that a random permutation of n letters has a
  given order is asymptotic to 1/n, and identifies that order exactly for all
  large n; a random baseline for the orders and cycle structures of
  permutations the corpus studies, such as the conjugacy map mod 2^n.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T18:25:18Z
---

# Beker (2025): The most probable order of a random permutation

[[_index|..]]

[[beker_2025_most_probable_order_random_permutation/theorem_1_1|theorem_1_1]]: For a uniform random permutation of n letters, the largest probability
M(n) that its order equals a given m satisfies M(n) ~ 1/n, and for large n
every m with probability at least 1/n is n-k for some k with
lcm(1,...,k) dividing n-k.

[[beker_2025_most_probable_order_random_permutation/theorem_1_2|theorem_1_2]]: For all sufficiently large n, the order of a uniform random permutation of
n letters takes the value m with the largest probability exactly when
m = n - max K_n, the least positive m divisible by every positive integer
up to n - m.

***

Adrian Beker, The most probable order of a random permutation. arXiv:2510.11698
(2025). The arXiv record names arXiv's non-exclusive distribution license
(arXiv:2510.11698), every other right reserved.

The copy read for this card is arXiv v1 (13 Oct 2025; the print is dated 14
October 2025). For a uniform random permutation of [n], let p_n(m) be the
probability its order equals m and M(n) the maximum of p_n(m) over m; let K_n
be the set of k in {0,...,n-1} with lcm(1,...,k) dividing n-k. Theorem 1.1
proves M(n) ~ 1/n and shows that for large n any m with p_n(m) >= 1/n has the
form n-k with k in K_n. Theorem 1.2 identifies the mode exactly: for all
sufficiently large n, p_n(m) = M(n) if and only if m = n - max K_n, which the
abstract restates as the least positive m divisible by every positive integer
up to n-m. Remark 1.3 says the hypothesis that n is large cannot be dropped
entirely, as numerical evidence shows counterexamples for small n, and that
the threshold extractable from the proofs is most probably too large to check
the remaining cases by a naive method. Remark 4.2 sharpens the asymptotic to
M(n) = 1/n + O(log n / n^2), best possible up to constants. The proof of
Theorem 1.1 studies the order of the permutation jointly with its number of
cycles, applying different local limit laws in the large, intermediate and
small cycle-count regimes while avoiding lower tail bounds for the cycle
count, and adapts, after refinements, methods from the collision-entropy work
of Acan, Burnette, Eberhard, Schmutz and Thomas; Theorem 1.2 adds a local
limit law for P(ord = n-k), k in K_n (Proposition 4.1). The paper presents
this as an answer to the question of Acan et al., which it attributes to
Erdos and Turan (Acta Math. Acad. Sci. Hungar. 19 (1968), p. 414).

Source: <https://arxiv.org/abs/2510.11698v1>.

**Results.** Labels and pages are those of v1.

- [[beker_2025_most_probable_order_random_permutation/theorem_1_1|Theorem 1.1]]
  (p. 2): M(n) ~ 1/n, and for large n every m with p_n(m) >= 1/n is n-k for
  some k in K_n.
- [[beker_2025_most_probable_order_random_permutation/theorem_1_2|Theorem 1.2]]
  (p. 2): for all sufficiently large n, p_n(m) = M(n) exactly when
  m = n - max K_n; the page also records Remark 1.3 (p. 2).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. The corpus studies particular
permutations through their cycles: the permutations Phi_n of Z/2^n induced
by the 3x+1 conjugacy map, whose cycle-structure results (order 2^{n-4} for
n >= 6, 1-cycle counts) the
[[bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias card]]
records without consuming them, and
[[../wiki/problems/collatz/collatz_1932_permutation/_index|Collatz's 1932 permutation]]
of Z, whose cycle through 8 is not known to be finite. This paper describes
the order of a uniform random permutation of n letters: for large n its most
likely value is n - max K_n, taken with probability asymptotic to 1/n
(Theorems 1.1 and 1.2), a baseline against which the order of a structured
permutation such as Phi_n can be set. It says nothing about any particular
permutation, nor about permutations of an infinite set such as Collatz's,
whose question is whether its cycles are finite. No claim or lead cites the
source.
