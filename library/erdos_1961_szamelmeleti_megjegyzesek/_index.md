---
name: erdos_1961_szamelmeleti_megjegyzesek
title: "Erdős (1961): Számelméleti megjegyzések, I."
desc: |
  Proves that the least quadratic non-residue, averaged over the primes up to
  x, tends to the sum of p_k / 2^k, from the density 2^{-k} of the primes
  whose least non-residue is the kth prime; conjectures the k-th power analogue
  and surveys bounds on the least primitive root. Context for the corpus's
  primitive-root and power-residue conditions on 2.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Erdős (1961): Számelméleti megjegyzések, I.

[[_index|..]]

[[erdos_1961_szamelmeleti_megjegyzesek/conjecture_4|conjecture_4]]: Erdős's conjecture that the least k-th power nonresidue n_k(p), summed
over the primes p < x, is (1 + o(1)) c_k x / log x, with the sufficient
condition he could not establish for k > 2.

[[erdos_1961_szamelmeleti_megjegyzesek/equation_3|equation_3]]: Erdős's theorem that the least quadratic nonresidue n_2(p), summed over
the primes p < x, is (1 + o(1)) (x / log x) times the sum of p_k / 2^k
over the primes p_k, the mean least quadratic nonresidue over the primes.

[[erdos_1961_szamelmeleti_megjegyzesek/problem_p11|problem_p11]]: Records the p. 11 remarks on the least primitive root r(p): the averaged
asymptotic seems very hard, r(p) is not even known not to tend to
infinity, it is not known that every prime p has a prime primitive root
q < p, and r(p) < c log p may well hold.

***

P. Erdős: Számelméleti megjegyzések, I. (Remarks on number theory, I., in
Hungarian), Mat. Lapok 12 (1961), 10--17 MR 26 #2410; Zentralblatt 154,294.
The copy read for this card is the eight-page scan at the Source URL below,
printed pp. 10--17 (printed p. n = PDF p. n - 9), read on the page images;
page citations are to the printed pages.

This Hungarian note (Remarks on number theory, I.) opens with a survey of upper
bounds for n_2(p), the least quadratic non-residue mod p: Gauss's
n_2(p) < 2 p^{1/2} + 1 for p = 1 mod 8, from a lemma of his first proof of
quadratic reciprocity, which Brauer sharpened by elementary means; Vinogradov's
n_2(p) < p^{1/(2 sqrt e)} (log p)^2 for large p, its refinement by Davenport
and the author, and Burgess's n_2(p) < p^{1/(4 sqrt e) + eps} for
p > p_0(eps) (on the scan the exponents of displays (1) and (2) show e to the
power 1/2 with no minus sign visible; the known bounds have e^{-1/2}),
together with Linnik's large-sieve result that for each eps only c(eps)
primes between n and n^2 have n_2(p) > p^eps. Answering a question of
L. Mirsky, the paper's own result is the average order (3): sum_{p < x} n_2(p)
= (1 + o(1)) (x / log x) sum_{k=1}^infinity p_k / 2^k, where p_k is the k-th
prime, proved by Linnik's method. Erdős then states the analogous conjecture
(4) for n_k(p), the least k-th power non-residue, sum_{p<x} n_k(p) =
(1+o(1)) c_k x / log x, explaining that the obstruction for k > 2 is the lack
of a good upper bound for the count of primes with n_k(p) > A(x); he raises the
same averaging question (unproved) for the least primitive root r(p) and
reviews bounds on r(p) due to Vinogradov, Hua, Shapiro and himself, and
Burgess--Wang. Among those questions (p. 11) Erdős notes that it is not even
known that every prime p has a prime q < p that is a primitive root of p.

The constant sum_{k>=1} p_k / 2^k in (3), numerically 3.67464396601...
(OEIS A098990): the theorem gives it the arithmetic meaning of the mean least
quadratic non-residue over primes. Pollack (J. Number Theory 132 (2012), eq.
(1.1)) states the theorem in English.

Source: <https://users.renyi.hu/~p_erdos/1961-23.pdf>. No notice is printed in
the file (PDF pp. 1--2 and 7--8 carry no copyright or license line); the hosting
archive's site footer speaks for the site, not the paper
(https://users.renyi.hu/~p_erdos/, read 2026-10-02, prints "(C) 2005-2007 All
rights reserved. All material on this site is for scientifics purposes only.");
Matematikai Lapok has no publisher page for 1961, so the publisher's page was
not consulted and no Crossref license is recorded; the term is unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Read status.** Claims checked for the three result pages below, read
clause by clause on the page images; the proof of (3) was read for structure
only. Nothing here is independently reviewed.

**Results.**

- [[erdos_1961_szamelmeleti_megjegyzesek/equation_3|Equation (3)]]
  (p. 10): sum_{p < x} n_2(p) = (1 + o(1)) (x / log x) sum_{k=1}^infinity
  p_k / 2^k, where n_2(p) is the least quadratic nonresidue mod p and p_k is
  the k-th prime; proved using Linnik's large sieve, answering a question of
  Mirsky.
- [[erdos_1961_szamelmeleti_megjegyzesek/conjecture_4|Conjecture (4)]]
  (p. 11): stated but not proved: sum_{p < x} n_k(p) = (1 + o(1)) c_k x / log x
  for the least k-th power nonresidue n_k(p); the obstacle for k > 2 is
  bounding the number of p < x with n_k(p) > A(x).
- [[erdos_1961_szamelmeleti_megjegyzesek/problem_p11|Problems on p. 11]]:
  a proof of sum_{p < x} r(p) = (1 + o(1)) c x / log x for the least
  primitive root r(p) seems very hard; it has not even been proved that r(p)
  does not tend to infinity with p, nor that every prime p has a prime
  primitive root q < p; Erdős thinks r(p) < c log p quite possible.

## Bears on

**Bears on.** Context for the corpus's primitive-root and power-residue
conditions on 2. [[korec_znam_1987_note_3x1/_index|Korec–Znám (1987)]] need 2
to be a primitive root modulo p^2; the
[[../wiki/research/wall/wallk/anchored_census_transport_l273/leads/hasse_even_order_density/_index|Hasse even-order density lead]]
uses Hasse's density 17/24 of the primes p with ord_p(2) even; and the L568
leads on
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/stabilization_index_import/_index|membership in the subgroup generated by 2]]
and on
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|multiplicative-order lower bounds]]
need the same arithmetic of 2 modulo primes. The paper's (7) (p. 12) is a
density statement of this kind for quadratic characters: by quadratic
reciprocity and the prime number theorem for progressions, the primes at
which p_1, ..., p_{k-1} are quadratic residues and p_k is not have relative
density 2^{-k}.
Its p. 11 remarks record as open Artin's conjecture for 2 and the question
whether the least primitive root r(p) tends to infinity. The paper proves
nothing about the order of 2 or about primitive roots, and no corpus page
consumes it.
