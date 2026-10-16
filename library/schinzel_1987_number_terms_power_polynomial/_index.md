---
name: schinzel_1987_number_terms_power_polynomial
title: "Schinzel (1987): On the number of terms of a power of a polynomial"
desc: |
  If f has T >= 2 terms, f^l has at least
  l + 1 + log(1 + log(T-1)/(l log 4l - log l))/log 2 terms in characteristic
  0 or above l deg f (the Rényi–Erdős conjecture follows), a bound that can
  fail in positive characteristic. Carry-free context for digit counts of
  powers and for F_q[x] analogues of the 3x+1 map.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Schinzel (1987): On the number of terms of a power of a polynomial

[[_index|..]]

[[schinzel_1987_number_terms_power_polynomial/schinzel_1987_number_terms_power_polynomial.pdf|schinzel_1987_number_terms_power_polynomial.pdf]]: ...

***

Schinzel, A., On the number of terms of a power of a polynomial. Acta Arith.
49 (1987), no. 1, 55-70. The scan is image-only and its rendered first and
last pages show no copyright or license line; the journal's volume listing
carries "Free download under CC-BY license" beside the article (DOI
10.4064/aa-49-1-55-70), as beside every article listed, and names no version
or URL for it
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/49,
read 2026-10-02), the article's own page not having been opened: the Creative
Commons Attribution license, with no version stated.

Schinzel proves the conjecture of Renyi, first published by Erdos, that Q_k
tends to infinity with k, where Q_k is the fewest nonzero coefficients that the
square of a complex polynomial with exactly k nonzero coefficients can have; his
general result covers arbitrary powers f^l. Theorem 1 states that for a field K,
f in K[x] and l in N, if f has T >= 2 terms and f^l has t terms, and either char
K = 0 or char K > l deg f, then t >= l + 1 + (log 2)^{-1} log(1 + log(T-1)/(l
log 4l - log l)); in particular Q_k > log log k / log 2. Theorem 2 gives the
same lower bound in positive characteristic under the explicit condition
l^{T-1}(T^2 - T + 2) < char K, and shows the condition cannot be dropped, since
for l not equal to (char K)^n there are f with T arbitrarily large and t <= 2l.
Theorem 3 proves that if f has a zero of multiplicity exactly n in the algebraic
closure of K then f has at least as many terms as (x - zeta)^n, generalizing a
theorem of Hajos and a 1986 International Mathematical Olympiad problem. The
method combines Hajos's lemma on multiplicities (Lemma 1), a lemma reducing
f(x)^l in K[x^d] to f in K[x^d] when f(0) != 0 and char K does not divide (l, d)
(Lemma 2), and a differential-operator sequence H_n = H_n(y, z; p) with degree
and divisibility properties (Lemma 3), inducted with respect to t. Schinzel
notes the gap between his lower bound and Erdos's upper bound Q_k < C_1 k^{1 -
C_2} remains large even for l = 2.

Source: <https://doi.org/10.4064/aa-49-1-55-70>.

**Results.**

- Theorem 1: For K a field, f in K[x], l in N, f with T >= 2 terms and f^l with
  t terms, and char K = 0 or char K > l deg f: t >= l + 1 + (log 2)^{-1} log(1 +
  log(T-1)/(l log 4l - log l)).
- Corollary Q_k bound: The least number Q_k of terms of the square of a k-term
  polynomial satisfies Q_k > log log k / log 2, so Q_k tends to infinity,
  proving the Renyi-Erdos conjecture.
- Theorem 2: In characteristic p > 0 the same lower bound holds when
  l^{T-1}(T^2 - T + 2) < char K; conversely, for l not a power of char K there
  exist f with T arbitrarily large and t <= 2l.
- Theorem 3: If f in K[x] has a zero zeta of multiplicity exactly n in the
  algebraic closure of K, then f has at least as many terms as (x - zeta)^n.
- Lemma 1: If g in K[x]\{0} has a zero xi != 0 of multiplicity at least m and
  either char K = 0 or char K > deg g, then g has at least m + 1 terms (Hajos).
- Lemma 3: The sequence H_0 = H, H_{n+1} = (dH_n/dy) p y + (dH_n/dz) z satisfies
  deg_y H_n <= deg_y H, deg_z H_n <= deg_z H, and an expansion H_n(x^p, x; p) =
  sum_k c(k,n) x^k d^k H(x^p,x;p)/dx^k.

## Bears on

**Bears on.** Indirect: carry-free context for the corpus's digit questions, not
a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/stewart_two_base_engine/_index|L568's Stewart two-base lead]]
rests on [[stewart_1980_two_bases/_index|Stewart (1980)]], which bounds from
below the number of nonzero digits of a large integer in bases 2 and 3 at once.
Counting the terms of a power of a polynomial is the carry-free analogue of
counting the nonzero digits of a power of an integer, such as the binary digits
of 3^k = (2 + 1)^k. Theorem 1 bounds the terms of f^l from below by a doubly
logarithmic function of the terms of f, in characteristic 0 or above l deg f;
Theorem 2 shows that in positive characteristic, for exponents l that are not
powers of the characteristic, a power can stay sparse while the polynomial has
arbitrarily many terms. Positive characteristic is the setting of the F_q[x]
analogues of the 3x+1 map carded at
[[matthews_leigh_1987_generalized_syracuse_fqx/_index|Matthews–Leigh (1987)]].
What the paper could supply is that polynomial model of sparsity under powers.
It says nothing about integers, carries or digits, and nothing about any
iteration, so it gives no digit bound for powers of 3. No claim or lead cites
it.
