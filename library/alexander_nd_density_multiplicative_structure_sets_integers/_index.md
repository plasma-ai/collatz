---
name: alexander_nd_density_multiplicative_structure_sets_integers
title: "Alexander (1967): Density and multiplicative structure of sets of integers"
desc: |
  Frames natural and logarithmic density as densities induced by weighted
  counting measures; a set of multiples has a logarithmic density equal to its
  lower natural density (Erdős-Davenport), and the division-chain results are
  sharpened. Context for the logarithmic- and natural-density conclusions of
  the positive-density convergence frontier.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:33:23Z
---

# Alexander (1967): Density and multiplicative structure of sets of integers

[[_index|..]]

[[alexander_nd_density_multiplicative_structure_sets_integers/alexander_nd_density_multiplicative_structure_sets_integers.pdf|alexander_nd_density_multiplicative_structure_sets_integers.pdf]]: ...

***

Alexander, Ralph, Density and multiplicative structure of sets of integers. Acta
Arith. 12 (1967), no. 4, 321--332. doi:10.4064/aa-12-4-321-332.

The paper develops a general framework of asymptotic densities induced by
sequences of measures (Section 1), applies it through a multiplicative
decomposition of a sequence (Section 2), and then sharpens the Erdős-Davenport
results on multiplicative sets D(M), the multiples of a set M, and on division
chains (Section 3). Theorem 3.6 (Erdős-Davenport, p. 328) shows every
multiplicative set has a logarithmic density, equal to its lower natural
density. Of the three division-chain theorems 3.10-3.12 (pp. 328-329), the
first two (3.10 and 3.11) sharpen the Erdős-Davenport division-chain result:
if C does not have zero logarithmic density then C contains a division chain
q_1, q_1 q_2, q_1 q_2 q_3, ... in which each successive quotient is composed
only of primes larger than (q_1...q_i)^{K_i} for any prescribed sequence K_i
(Theorem 3.10). The third, Theorem 3.12, needs a stronger hypothesis: it gives
the analog with primes larger than (q_1...q_i) raised to the power
h(q_1...q_i), for an arbitrary h in the class Omega, when the lower
logarithmic density is positive. Theorem 3.13 (p. 329) shows that Theorem 3.10
is best possible: for any Psi(n) tending to infinity there is a sequence of
positive upper logarithmic density with no division chain whose quotients use
only primes above d_i^{Psi(d_i)}. Theorem 3.19 (p. 331) concerns the
irregularity of prime factors of almost all integers: for any positive integer r
and suitable f, all but a set of zero natural density of integers n have prime
factors p_1 < ... < p_t with p_{i+1} > f(p_i) for at least r values of i,
complementing a related theorem of Erdős; Theorem 3.20 shows this fails for
faster-growing f.

Source:
<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/12/4/96312/density-and-multiplicative-structure-of-sets-of-integers>.
The image-only scan carries an "icm©" mark at the head of each spread but no
license line, and the publisher's record
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/12/4/96312/density-and-multiplicative-structure-of-sets-of-integers,
read 2026-10-02) offers the PDF under the link "Free download under CC-BY
license", a Creative Commons Attribution license whose version the record does
not name.

**Results.**

- Theorem 3.10: If C does not have zero logarithmic density then, for any
  prescribed positive K_1, K_2, ..., C contains a division chain q_1, q_1 q_2,
  q_1 q_2 q_3, ... in which q_{i+1} is composed entirely of primes greater than
  (q_1 ... q_i)^{K_i}.
- Theorem 3.12: If C has positive lower logarithmic density and h is an
  arbitrary element of the class Omega, C contains a division chain whose
  successive quotients use only primes greater than (q_1 ... q_i) raised to the
  power h(q_1 ... q_i).
- Theorem 3.13: For any arithmetic function Psi tending to infinity there is a
  sequence of integers of positive upper logarithmic density containing no
  division chain d_1 < d_2 < ... with d_{i+1}/d_i composed of primes greater
  than d_i^{Psi(d_i)}, so Theorem 3.10 is best possible.
- Theorem 3.19: For any positive integer r and f(n) = g(n)^{h(n)}, with g(n)
  the greatest prime factor of n and h in the class Omega, all but a set of zero
  natural density of integers n have prime factors p_1 < ... < p_t with p_{i+1}
  > f(p_i) for at least r values of i.
- Theorem 3.20: If f(n) = n^{h(n)} with sum over n of 1/(n h(n) log n)
  convergent, then l(A(f)) > 0, showing Theorem 3.19 fails for faster-growing f.
- Theorem 3.6 (Erdős-Davenport): Every multiplicative set C has a logarithmic
  density, and it equals the lower natural density of C.

## Bears on

**Bears on.** Context, not a consumed result. The frontier map's
[[../wiki/research/frontiers|positive-density convergence section]] records
Mazur's results in natural density, and
[[mazur_2026_natural_density_log_time/_index|Mazur's natural-density paper]]
strengthens the logarithmic-density conclusion of
[[tao_2019_almost_all_orbits/_index|Tao's almost-bounded-values theorem]] to
natural density. This paper sets both notions in one frame, densities induced
by weighted counting measures (Definition 1.2: weights 1 give natural density,
weights 1/i logarithmic density), and Theorem 3.6 is a case where they meet: a
set of multiples has a logarithmic density, equal to its lower natural density,
though by Besicovitch's example, recalled in the introduction, it need not have
a natural density. Theorem 3.6 applies only to sets of multiples and the paper
says nothing about Collatz orbits, so nothing here converts a
logarithmic-density conclusion into a natural-density one; the paper is
background for reading the two conventions side by side. No claim or lead
cites it.
