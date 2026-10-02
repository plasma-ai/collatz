---
name: library/shorey_1980_greatest_prime_factor
title: "Shorey (1980): on the greatest prime factor of ax^m + by^n"
desc: |
  Shorey (1980), Acta Arith. 36, 21–25: an effective Theorem (page 21) on
  w z^m = f(x, y) for a binary form f with two distinct roots, and its
  Corollary (page 22), P[ax^m + by^n] ≫_{a,b,n} ((log m)(log log m))^{1/2}
  for |x| > 1, (ax, by) = 1 and m > e^e, by Gelfond–Baker theory; cited by
  L372's P2 citation audit and L526's mixed-exponent quantifier wall for
  its fixed-n dependence. Journal scan held (no text layer); Corollary
  claims checked, proof not read.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-22T05:58:28Z
updated: 2026-09-22T05:58:46Z
---

# Shorey (1980): on the greatest prime factor of ax^m + by^n

[[library/_index|..]]

[[library/shorey_1980_greatest_prime_factor/shorey_1980_greatest_prime_factor.pdf|shorey_1980_greatest_prime_factor.pdf]]: ...

***

## Source and access

T. N. Shorey, *On the greatest prime factor of (ax^m + by^n)*, Acta
Arithmetica **36** (1980), no. 1, 21–25. DOI
[10.4064/aa-36-1-21-25](https://doi.org/10.4064/aa-36-1-21-25). The running
head reads "ACTA ARITHMETICA XXXVI (1980)"; the author's affiliation is the
Tata Institute of Fundamental Research, Bombay, and the last page records
"Received on 14. 12. 1976 and in revised form on 24. 5. 1977". The held file is
the scan in the Polish digital mathematics library,
`https://matwbn.icm.edu.pl/ksiazki/aa/aa36/aa3613.pdf`, fetched 2026-09-21;
the publisher's article page for the DOI offers the article as an open-access
download under a CC-BY license, no version named (read 2026-10-02). It has 3
landscape PDF pages with two printed pages each: PDF page 1 carries page 20
(the end of the preceding article) and page 21, PDF page 2 carries pages 22–23,
and PDF page 3 carries pages 24–25, so the article is complete. The scan has no
text layer, so everything must be read on the page images. Held as
[shorey_1980_greatest_prime_factor.pdf](shorey_1980_greatest_prime_factor.pdf):
231,254 bytes, SHA-256
`241f281ae0d746c6601ac8bdee87e555a7ad499dc1521b37303a9e58e047770c`.

## Digest and reading status

The page images were checked when the file was filed against the pages the
corpus cites, which are the whole article, and the Theorem (page 21) and the
Corollary (page 22) were then read clause by clause on the page images
against the two consumers named below. As printed, section 2 fixes a real
number c between 0 and 1 and an integer m greater than 1 and sets
A = max(2, exp(c((log m)(log log m))^{1/2})) and
B = max(2, c((log m)(log log m))^{1/2}); S is the set of all non-zero
integers composed of primes not exceeding B; the Theorem takes a binary
form f ∈ Q[x, y] of degree n with f(1, 0) ≠ 0, with f(x, 1) having at least
two distinct roots and the heights of the coefficients of f at most A, and
asserts, for a positive integer d, effectively computable positive constants
c, c_1 depending only on n and d such that the equation (1) w z^m = f(x, y)
in integers m, w, x, y, z with w ∈ S, y ∈ S, (x, y) = d and |z| > 1 implies
m < c_1. Page 22 writes P[x] for the greatest prime factor of the integer x
and states the Corollary as an immediate consequence strengthening Theorem 3
of [5]: let n > 1 be an integer and a, b non-zero integers; then for all
non-zero integers x, y, m with |x| > 1, (ax, by) = 1 and m > e^e,
P[ax^m + by^n] ≫_{a,b,n} ((log m)(log log m))^{1/2}, where the constant
implied by ≫ depends only on a, b, n and is effectively computable; the
Corollary follows from the Theorem by writing ax^m + by^n = c'z^n with the
smallest possible integer c' and applying the Theorem to
ax^m = f(y, z) = −by^n + c'z^n. Section 1 says every result depends on
Gelfond–Baker theory of linear forms in logarithms, and page 22 names Baker
[2] and van der Poorten [3] as the results the proof uses. The paper prints
no stronger power of log m than the displayed square root. No result page
is extracted; the proof of the Theorem (pages 22–25) was not read.

**Hooks.**
[[research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p2_cf_sunit_citations|L372's P2 citation audit]]
cites the paper by DOI in its greatest-prime-factor strand and names the
held copy on this card, with the Corollary read there on the page image; its
recorded statement, the effective corollary at fixed n with constants
depending on a, b and n, agrees with the print, and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/_index|L526's mixed_exponent_prime_frontier route]]
lists the Corollary's ((log m)(log log m))^{1/2} bound under Shorey 1980, and
the power log m under Bugeaud 1998, in the row of its mixed-exponent
quantifier wall whose gap is exactly the constant's dependence on n; the
row's hypotheses (n > 1, a, b non-zero, |x| > 1, (ax, by) = 1, m > e^e) and
its bound agree with the print. Neither page consumes the result in a
claim, and Bugeaud's 1998 note is not held. On the same shelf,
[[library/stewart_1975_greatest_prime_factor/_index|Stewart (1975)]] and
[[library/stewart_2013_divisors_lucas_lehmer/_index|Stewart (2013)]] bound
greatest prime factors of other special values.

**Read status: claims checked.** The Theorem (page 21) and the Corollary
(page 22) were read clause by clause on the page images and compared with
the two consumers named above, which agree with the print; the proof
(pages 22–25) was not read, and this card extracts no result.
