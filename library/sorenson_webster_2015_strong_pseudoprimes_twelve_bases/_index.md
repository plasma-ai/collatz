---
name: sorenson_webster_2015_strong_pseudoprimes_twelve_bases
title: "Sorenson–Webster (2015): Strong pseudoprimes to twelve prime bases"
desc: |
  Computes the least strong pseudoprimes to the first 12 and 13 prime bases
  by a search that sieves with lambda_p, the lcm of the orders of the bases
  modulo p, and with the 2-adic signatures of those orders, and bounds its
  running time. Context for the index lcm(ord_p 2, ord_p 3) of the cycle
  question's divisor lattice (L73).
tags: []
sources: []
license: reserved
created: 2026-09-06T00:03:55Z
updated: 2026-10-08T17:21:06Z
---

# Sorenson–Webster (2015): Strong pseudoprimes to twelve prime bases

[[_index|..]]

[[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_1_1|theorem_1_1]]: Sorenson and Webster's computed values of psi_12 and psi_13, the smallest
strong pseudoprimes to the first 12 and the first 13 prime bases:
psi_12 = 318665857834031151167461 and
psi_13 = 3317044064679887385961981.

[[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_1_2|theorem_1_2]]: Sorenson and Webster's running-time bound: for a bound B and an m that grows
with B, an algorithm finds every integer up to B that is a product of exactly
two primes and a strong pseudoprime to the first m prime bases, using at most
B^(2/3+o(1)) arithmetic operations.

[[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_3_8|theorem_3_8]]: Sorenson and Webster's conditional running time: assuming their Conjecture
3.6 on sums of 1/lambda over integers whose prime factors share a
signature, their algorithm finds every strong pseudoprime to the first m
prime bases up to B in B^(2/3+o(1)) time, when m tends to infinity with B.

***

Jonathan Sorenson and Jonathan Webster, “Strong pseudoprimes to twelve
prime bases,” [arXiv:1509.00864v1](https://arxiv.org/abs/1509.00864v1) (2015),
subsequently published in *Mathematics of Computation* 86 (2017), 985–1003, DOI
[10.1090/mcom/3134](https://doi.org/10.1090/mcom/3134). The arXiv record names
arXiv's non-exclusive distribution license (arXiv:1509.00864), every other right
reserved.

For $m\ge1$ let $\psi_m$ be the smallest integer that is a strong
pseudoprime to each of the first $m$ prime bases (p. 1). The paper computes
$\psi_{12}$ and $\psi_{13}$ by a computer search, confirms Jian and Deng's
$\psi_9=\psi_{10}=\psi_{11}$, and analyses the running time of its search
algorithm: unconditionally for candidates with two prime factors, and under
a conjecture of its own for any number of prime factors, which the abstract
calls a reasonable heuristic assumption. Labels and pages below are those of
arXiv v1.

Read status: claims checked for the results linked below, statements read
clause by clause on the printed pages of arXiv v1; the computation is not
repeated and no proof is checked step by step.

**Results.**

- [[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_1_1|Theorem 1.1 (p. 2)]]:
  $\psi_{12}=318665857834031151167461$ and
  $\psi_{13}=3317044064679887385961981$.
- [[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_1_2|Theorem 1.2 (p. 2)]]:
  for a bound $B>0$ and an integer $m>0$ that grows with $B$, an
  algorithm finds all
  integers up to $B$ that are products of exactly two primes and strong
  pseudoprimes to the first $m$ prime bases in at most $B^{2/3+o(1)}$
  arithmetic operations.
- [[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_3_8|Theorem 3.8 (p. 13)]]:
  assuming Conjecture 3.6 (p. 10), the algorithm finds all strong
  pseudoprimes up to $B$ to the first $m$ prime bases in $B^{2/3+o(1)}$
  time, if $m\to\infty$ with $B$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. The paper's search is organized
by two invariants of a prime $p$: $\lambda_p$, the least common multiple of
the multiplicative orders of the bases $2,3,5,\ldots$ modulo $p$ (p. 5), and
the signature of $p$, the vector of the $2$-adic valuations of those orders
(p. 3). With the first two bases alone, $\lambda_p$ is
$\operatorname{lcm}(\operatorname{ord}_p2,\operatorname{ord}_p3)$, the index
of the lattice that
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73, the cycle area's divisor-lattice structure]]
attaches to every prime dividing some $2^n-3^k$;
[[../wiki/theory/g0_cycles/L74_forced_prime_classes/_index|L74]], in the same
band, records the residue classes such primes are forced into. The paper uses
these invariants as sieving data for pseudoprime candidates. It proves nothing
about the primes dividing $2^n-3^k$, and its sums of $1/\lambda$ (Lemma 3.4
and Conjecture 3.6, p. 10) run over primes, or over integers whose prime
factors share a signature, not over the divisors of that family. No claim or
lead cites the source.
