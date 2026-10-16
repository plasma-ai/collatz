---
name: velammal_1995_is_binomial_coefficient_squarefree
title: "Velammal (1995): Is the binomial coefficient (2n choose n) squarefree?"
desc: |
  Proves that binom(2n, n) is not squarefree for any n > 4: analytically for
  n >= 2^8000, and below that by a base-P digit criterion with a computer
  check of the base-P digits of 2^j for primes P < 100. Context for the
  digits of powers of 2 in base 3 and other bases, beside Lagarias (2009)
  and Stewart (1980).
tags: []
sources: []
license: unstated
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:17:13Z
---

# Velammal (1995): Is the binomial coefficient (2n choose n) squarefree?

[[_index|..]]

[[velammal_1995_is_binomial_coefficient_squarefree/main_theorem|main_theorem]]: Velammal's proof of the Erdős conjecture that the binomial coefficient of
2n choose n is not squarefree for any n greater than 4.

[[velammal_1995_is_binomial_coefficient_squarefree/theorem_2|theorem_2]]: Velammal's digit criterion: if at least two base-P digits of n are at
least (P+1)/2, for a prime P, then P^2 divides the binomial coefficient of
2n choose n.

[[velammal_1995_is_binomial_coefficient_squarefree/theorem_p24|theorem_p24]]: Velammal's explicit form of Sárközy's theorem: for every n at least
2^8000 the binomial coefficient of 2n choose n is not squarefree.

***

Velammal, G., Is the binomial coefficient {$\binom {2n}n$} squarefree?.
Hardy-Ramanujan J. 18 (1995), 23--45. DOI 10.46298/hrj.1995.132. No notice is
printed in the scan (its first page, p. 23, carries only the header
"Hardy-Ramanujan Journal Vol.18 (1995) 23-45"); the article's page shows only
"Hal authorisation v1", a deposit authorization and not a reuse grant
(https://hrj.episciences.org/132, read 2026-10-02); the journal's home page
offers the collection free of charge and names no license
(https://hrj.episciences.org/, read 2026-10-02), and its publishing-policies
page states Diamond Open Access under "Creative Commons - Attribution - CC BY
4.0" for published articles without stating that the policy covers the digitized
back volumes (https://hrj.episciences.org/page/publishing-policies, read
2026-10-02); the term is unstated.

The paper proves Erdős's conjecture that the central binomial coefficient
$\binom{2n}{n}$ is not squarefree for any $n>4$. Sárközy had shown this
for all sufficiently large $n$, using Jutila's estimates for sums
$\sum_{p\le x}e(2\pi i\theta/p)$ to estimate
$\sum_{p\le x}\log p\,e^{2\pi i\theta/p}$; Velammal instead applies
Vaughan's identity and the theory of exponent pairs, which gives better
estimates, and computes the constants explicitly. The unnumbered Theorem
(p. 24) states that $\binom{2n}{n}$ is never squarefree for
$n\ge2^{8000}$. Writing $\binom{2n}{n}=(s(n))^2q(n)$ with $q(n)$
squarefree, the proof bounds $\log s(n)$ below by the sum of $\log p$ over
primes $p\in(\sqrt n,\sqrt{2n}\,]$ with $\{n/p\}\ge1/2$, each of
which divides $\binom{2n}{n}$ to at least the second power, and shows
that sum positive. The range $4<n<2^{8000}$ is handled by direct methods:
Theorem 2 (p. 43) gives $P^2\mid\binom{2n}{n}$ when at least two
base-$P$ digits of $n$ are at least $(P+1)/2$; the paper's $P=2$ step leaves
only $n=2^j$, $2<j\le8000$, and a computer check finds a prime $P<100$
meeting the hypothesis of Theorem 2 for each such $j$ except $j=4$, where
$3^2\mid\binom{32}{16}$ is recorded directly. A postscript (p. 45)
records that J. W. Sander, J. Number Theory 46 (1994), 372--384, points out
that G. Velammal, A. Granville and O. Ramaré proved the conjecture
independently of each other.

Source: <https://hrj.episciences.org/132>.

**Results.**

- [[velammal_1995_is_binomial_coefficient_squarefree/main_theorem|Main theorem]] (abstract, p. 23; proof completed
  p. 43): $\binom{2n}{n}$ is not squarefree for any $n>4$.
- [[velammal_1995_is_binomial_coefficient_squarefree/theorem_p24|Theorem]] (p. 24): for $n\ge2^{8000}$,
  $\binom{2n}{n}$ is never squarefree.
- [[velammal_1995_is_binomial_coefficient_squarefree/theorem_2|Theorem 2]] (p. 43): if at least two base-$P$ digits of
  $n$ are at least $(P+1)/2$, for a prime $P$, then $P^2\mid\binom{2n}{n}$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. For $4<n<2^{8000}$ the paper's
$P=2$ step leaves only $n=2^j$, and that case is settled by the base-$P$
digits of powers of $2$:
[[velammal_1995_is_binomial_coefficient_squarefree/theorem_2|Theorem 2]]
asks for two base-$P$ digits of $2^j$ at least $(P+1)/2$, which for $P=3$
means two ternary digits equal to $2$, and the paper reports a computer check
finding such a prime $P<100$ for every $j$ with $2<j\le8000$ except $j=4$.
The ternary digits of powers of $2$ are the subject of
[[lagarias_2009_ternary_expansions_powers_2/_index|Lagarias (2009)]], which
bounds how often doubling omits the ternary digit $2$, and digits of one
integer in two multiplicatively independent bases are the subject of
[[stewart_1980_two_bases/_index|Stewart (1980)]], the published anchor of
[[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine/_index|L419's stewart_two_base_engine lead]].
The paper's check is a finite computation over $j\le8000$, not rerun here;
it makes no asymptotic statement about the digits of $2^j$ in any base, and it
bounds neither the frequency of digit omission nor the number of nonzero
digits in two bases. No lead or claim consumes the source.
