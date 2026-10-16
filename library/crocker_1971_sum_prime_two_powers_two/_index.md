---
name: crocker_1971_sum_prime_two_powers_two
title: "Crocker (1971): On the sum of a prime and of two powers of two"
desc: |
  Proves that infinitely many odd integers are not a prime plus two positive
  powers of 2, by a covering system on the exponents carried to primes p with
  2^m ≡ 1 (mod p) and by products of divisors of Fermat numbers. Context for
  representations by powers of 2 and for covering-congruence exclusions.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-16T00:44:01Z
---

# Crocker (1971): On the sum of a prime and of two powers of two

[[_index|..]]

[[crocker_1971_sum_prime_two_powers_two/lemma_ii|lemma_ii]]: For n at least 3 and w congruent to 1 modulo 16, a product w B_0 ... B_{n-1}
at most 2^(2^n) - 1, with each B_i > 1 dividing 2^(2^i) + 1, is not a prime
plus two distinct positive powers of 2.

[[crocker_1971_sum_prime_two_powers_two/theorem_i|theorem_i]]: Crocker's covering-congruence construction of infinitely many distinct odd
integers that are not the sum of a prime and two positive powers of 2, with
the properties of the constructed integers that a parity bridge to even
integers consumes.

***

Crocker, Roger, On the sum of a prime and of two powers of two. Pacific J. Math.
36 (1971), no. 1, 103-107, DOI 10.2140/pjm.1971.36.103.

Earlier work had shown infinitely many odd integers are not of the form prime
plus a single power of two, disproving a nineteenth-century conjecture, and
Crocker settles the next case negatively. Theorem I says that infinitely many
distinct positive odd integers have no representation p + 2^a + 2^b with p prime
and a, b > 0. The construction generalizes the counterexample on p. 413 of
Sierpiński's Elementary Theory of Numbers, whose method the paper calls a slight
modification of that of Erdős's 1952 paper in Mat. Lapok: an overlapping
covering system x = a_i (mod m_i), 1 <= i <= h, of the exponents becomes the
simultaneous system t = 2^{a_i} (mod p_i) for distinct odd primes p_i with
2^{m_i} = 1 (mod p_i), t = c (mod p_{h+1}) with p_{h+1} = 2^p - 1 a Mersenne
prime and c avoiding every p_i + 2^d modulo p_{h+1}, and t odd, so that for
every positive power 2^d < t the difference t - 2^d is a multiple of some p_i
other than p_i itself. Lemmas I and II, obtained by the method of the author's
earlier note (Lemma I, which the author says was communicated by Schinzel, also
appears in Sierpiński's book; Lemma II is this paper's generalization of it),
show that for n >= 3 the number 2^{2^n} - 1 and suitable products
w B_0 ... B_{n-1} are not a prime plus two distinct positive powers of two;
combining Lemma II with the covering system excludes both a prime plus one
positive power of two and a prime plus two distinct positive powers of two,
from which Theorem I follows immediately. Crocker also remarks that the
analogous question for bases other than 2 is easy.

Crocker's construction gives the integers $t$ of Theorem I as
$t=w\prod_{i<n}B_i$ with $w\equiv1\pmod{16}$, $B_i\mid2^{2^i}+1$, $k=10$ and
$G_{10}=(2^{2^{10}}+1)/(2^{12}\cdot11131+1)$; in its proof each $t$ is
congruent to $-1$ modulo $16$, divisible by $B_0B_1=15$ and larger (hence
composite, a consequence the paper does not state), and, through the
simultaneous system (2), not a prime plus a positive power of $2$. These
properties of the construction, not the theorem statement alone, are what a
parity bridge consumes: $N=t+1$ is even and not a prime plus at most three
powers of $2$, the Grechuk variant. The two Lean proofs of the variant accepted
by the bounty site Conjectures.io re-prove the construction with the same
$k=10$ and cofactor $45592577$ and close the exponent-zero and equal-exponent
boundary cases that the paper states only for positive exponents; see the
[[daryxx_2026_erdos_problem_10_grechuk_partial_result/_index|gist card]].

Source: <https://msp.org/pjm/1971/36-1/p09.xhtml>. The copy read for this card
carries a journal cover page and pp. 103-107; its retrieval date is not
recorded. No copyright line is printed; the journal's article page shows
"© Copyright 1971 Pacific Journal of Mathematics. All rights reserved."
(https://msp.org/pjm/1971/36-1/p09.xhtml, read 2026-10-02), every other right
reserved.

**Read status.** Claims checked: Theorem I, Lemma II and the proof of Theorem
I (pp. 103-107) were read on the page images; the numerical
verification of the covering system (1) and the existence of the primes $p_i$
and the residue $c$ on p. 107 were not re-derived.

**Results.**
[[crocker_1971_sum_prime_two_powers_two/theorem_i|Theorem I]]
(p. 103);
[[crocker_1971_sum_prime_two_powers_two/lemma_ii|Lemma II]]
(p. 104), the exclusion of a prime plus two distinct positive powers of $2$
that the construction rests on.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context for representations by powers of $2$ and for
covering-congruence exclusions, not a consumed result: no claim or research
page studies representations as a prime plus powers of $2$, and none cites the
paper. The exclusion is a covering-congruence construction. Each prime $p_i$
of the system (2) has $2^{m_i}\equiv1\pmod{p_i}$ and $t\equiv2^{a_i}$ modulo
it, so $p_i$ divides $t-2^d$ whenever $d\equiv a_i\pmod{m_i}$: divisibility
depends only on the exponent's residue, the one-base form of the periodicity
that [[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]
states for $2^a-3^b$ through a lattice of index
$\operatorname{lcm}(\operatorname{ord}_p2,\operatorname{ord}_p3)$. On the cycle
front,
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity/_index|L526's closed auxiliary-modulus lead]]
records that a covering-congruence program reading the closure demand modulo
an $M$ coprime to the cycle denominator can never exclude a word, so the
technique does not transfer there as it stands. The
[[daryxx_2026_erdos_problem_10_grechuk_partial_result/_index|gist card]]
records the construction carried into a Lean file. No lead is opened and no
verdict changes.
