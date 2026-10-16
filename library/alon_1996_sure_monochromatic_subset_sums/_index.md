---
name: alon_1996_sure_monochromatic_subset_sums
title: "Alon–Erdős (1996): Sure monochromatic subset sums"
desc: |
  Determines up to logarithmic factors the least number of colors needed to
  color 1..n-1 with no monochromatic subset summing to n, the lower bound
  through Sárközy's theorem that the subset sums of a dense set contain a long
  arithmetic progression; a possible covering tool for the subset-sum image
  mod M in L526's corner window.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Alon–Erdős (1996): Sure monochromatic subset sums

[[_index|..]]

[[alon_1996_sure_monochromatic_subset_sums/alon_1996_sure_monochromatic_subset_sums.pdf|alon_1996_sure_monochromatic_subset_sums.pdf]]: ...

***

Alon, Noga and Erdős, Paul, Sure monochromatic subset sums. Acta Arith. 74
(1996), no. 3, 269-272. DOI 10.4064/aa-74-3-269-272.

For n > 1 let f(n) be the least number of colors needed to color {1,...,n-1}
so that no color class has a subset whose elements sum to n. Theorem 1.1 proves
c_1 n^{1/3}/log^{4/3} n <= f(n) <= c_2 n^{1/3} (log log n)^{1/3} / log^{1/3} n,
answering yes to Erdős's question whether, for every eps > 0,
f(n) > n^{1/3-eps} for all n > n_0(eps). The upper bound (Section 2) is
explicit: cover {1,...,n-1} by the intervals A_k = [n/(k+1), n/k) for k <= s
with s = n^{1/3}(log log n)^{1/3}/log^{1/3} n, by the sets B_p of multiples of
primes p <= s not dividing n, and by arbitrary blocks C_j of size at most s
covering the leftovers, whose count is controlled by Brun's sieve. The lower
bound (Section 3) rests on a theorem of Sárközy (Theorem 3.1): for m > 2500,
the subset sums of any subset of {1, ..., m} with 1000(m log m)^{1/2} elements
contain a long arithmetic progression. Lemma 3.2 and Corollaries 3.3 and 3.4
carry this to sets of primes, and it is applied to a monochromatic set of
primes between n^{2/3} log^{1/3} n/200 and n^{2/3} log^{1/3} n/100, which the
pigeonhole principle and the prime number theorem supply.
The authors state they suspect the upper bound is nearer the truth, leaving the
exact order open.

Source:
<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/74/3/108987/sure-monochromatic-subset-sums>.
The file's text layer carries no copyright or license line; the publisher's
record labels the PDF download "Pobierz zgodnie z CC-BY", which the English site
renders "Free download under CC-BY license", a Creative Commons Attribution
license with no version or URL named
(https://www.impan.pl/get/doi/10.4064/aa-74-3-269-272, read 2026-10-02); the
site footer "Copyright © 2026 by IMPAN. All rights reserved." speaks for the
site, not the article.

**Results.**

- Theorem 1.1: There are positive constants c_1, c_2 with c_1 n^{1/3}/log^{4/3}
  n <= f(n) <= c_2 n^{1/3}(log log n)^{1/3}/log^{1/3} n for all n > 1, where
  f(n) is the least number of colors on {1,...,n-1} with no monochromatic
  subset summing to n.
- Upper bound construction (Section 2): The intervals A_k = [n/(k+1), n/k) for k
  <= s, the sets B_p of multiples of primes p <= s not dividing n, and blocks
  of at most s of the sieve leftovers (all below n/s) cover {1,...,n-1} with no
  class containing a subset summing to n.

## Bears on

**Bears on.** A weak, one-remove link and a possible technique, not a consumed
result. In
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the corner window's p-adic depth wall]]
(Theorem 7, a candidate proof awaiting adversarial audit), the carry set of a
cell contains a translate of the subset sums of s weights 3^{k-i} 2^{2i-2},
each a unit modulo every M prime to 6, so its image mod M is all of Z/M and
such a modulus excludes nothing when M <= s+1; above that bound the covering
rests on computation only. Lemma 3.2 here prints the same growth step: d-1
positive integers prime to d have subset sums in every class mod d. Sárközy's
theorem (Theorem 3.1), that the subset sums of a set of 1000(m log m)^{1/2}
elements of {1,...,m} contain a long arithmetic progression, is a candidate
tool for proving larger moduli blind as well, but it does not apply as stated:
it needs a set dense in an interval, while the weights grow geometrically.
Covering only shows that a modulus excludes nothing, and it says nothing at the
full modulus Delta, which sits above the covering threshold. No claim or lead
cites the source.
