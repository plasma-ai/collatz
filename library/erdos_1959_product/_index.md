---
name: erdos_1959_product
title: "Erdős–Szekeres (1959): On the product ∏_{k=1}^n (1 − z^{a_k})"
desc: |
  The least maximum modulus f(n) on the unit circle of a product of n factors
  1 - z^(a_i) satisfies f(n) >= sqrt(2n) and f(n)^(1/n) -> 1, through a bound
  for products of |1 - e^(2 pi i t alpha)| away from small-denominator
  rationals. Context for the Thue–Morse product and the Mahler-series pages
  built on the Thue–Morse word.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:43:12Z
---

# Erdős–Szekeres (1959): On the product ∏_{k=1}^n (1 − z^{a_k})

[[_index|..]]

[[erdos_1959_product/conjecture_p30|conjecture_p30]]: The question (4) that Erdős and Szekeres pose for the points
exp(2 pi i k alpha), and the old conjecture of Erdős they record as
implying it: for every sequence of points on the unit circle, the
maximum over the circle of the product of the distances to the first n
points is unbounded in n.

[[erdos_1959_product/theorem_1|theorem_1]]: For every epsilon and all n beyond a threshold, the product over t up to n
of the modulus of one minus e to the 2 pi i t alpha is below (1+epsilon) to
the n, unless alpha lies within 1/(epsilon n) but not within 1/(Bn) of a
rational p/q with q at most A, where A and B depend only on epsilon.

[[erdos_1959_product/theorem_2|theorem_2]]: Erdős and Szekeres's main result: f(n), the least over exponents
a_1 <= ... <= a_n of the maximum modulus on the unit circle of the product
of the terms one minus z to the a_i, satisfies f(n)^(1/n) -> 1, so f(n)
grows more slowly than every exponential.

[[erdos_1959_product/theorem_3|theorem_3]]: The lower bound f(n) >= sqrt(2n) for the least maximum modulus on the unit
circle of a product of n terms one minus z to the a_i, which Erdős and
Szekeres call nearly trivial and could not improve.

***

P. Erdős, G. Szekeres: On the product $\prod^n_{k=1} (1-z^{a_k})$, Acad. Serbe
Sci. Publ. Inst. Math. 13 (1959), 29--34 (MR 23 #A3721; Zentralblatt 97,33).

For positive integers a_1 <= ... <= a_n write M(a_1,...,a_n) for the maximum of
the modulus of the product of (1 - z^{a_i}) over the unit circle, and f(n) for
the minimum of M over all choices of the exponents. Erdős and Szekeres note that
M(a_1,...,a_n) <= 2^n, "equality if and only if" the greatest common divisor of
the exponents exceeds 1 or all exponents equal 1 (p. 29). As printed the
equality condition fails both ways (an observation of this card): for the
exponents 2 and 4 the maximum is 16/(3 sqrt 3) < 4, and for 1 and 3 it is 4,
attained at z = -1; equality holds exactly when some z on the circle has
z^{a_i} = -1 for every i, that is when the highest power of 2 dividing a_i
is the same for every i. They prove the lower bound f(n) >= sqrt(2n)
(Theorem 3, p. 34), which they call nearly trivial and are unable to improve.
Their main result (Theorem 2, p. 33) is that f(n)^{1/n} tends to 1 as n tends
to infinity, so the minimal maximum modulus grows more slowly than any
exponential; it rests on Theorem 1 (pp. 31--32), which bounds
the product of |1 - e^{2πitα}| over t <= n by (1+ε)^n unless α lies close to,
but not too close to, a rational with small denominator. They remark (p. 29)
that a refinement of the method may give f(n) < exp(n^{1-c}) for some c < 1,
without proving it, and they say the determination of f(n) seems to be a very
difficult question. They also remark that the limit of M(1,2,...,n)^{1/n} exists
and lies between 1 and 2, and they outline why, for almost all α
(Lebesgue-almost all), the product of the distances |1 - e^{2πikα}| over k <= n
has lower limit 0.

Source: <https://users.renyi.hu/~p_erdos/1959-17.pdf>. The file is an offprint
("Extrait des Publications de l'Institut Mathématique T. XIII, Beograd 1959")
that prints no notice on pp. 1--2 or 6--7; the hosting archive's site footer
speaks for the site, not the paper (https://users.renyi.hu/~p_erdos/, read
2026-10-02: "(C) 2005-2007 All rights reserved. All material on this site is for
scientifics purposes only."); the publisher's site could not be read on
2026-10-02 (publications.mi.sanu.ac.rs refused the connection), and the card
records no DOI, so no Crossref record was available; the term is unstated.

**Results.**
[[erdos_1959_product/theorem_1|Theorem 1]] (pp. 31--32);
[[erdos_1959_product/theorem_2|Theorem 2]] (p. 33);
[[erdos_1959_product/theorem_3|Theorem 3]] (p. 34);
[[erdos_1959_product/conjecture_p30|the conjecture and question (4)]]
(p. 30, unnumbered). Lemma 1 (p. 31) is a proof step of Theorem 1,
summarized on its page. The remarks of pp. 29--30 on the limit of
$M(1,2,\ldots,n)^{1/n}$ and on the products of $\lvert1-e^{2\pi ik\alpha}\rvert$
for almost all $\alpha$ (summarized above), and the problem posed on p. 31
for an arbitrary increasing sequence $a_k$, have no result pages.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, for the corpus's Thue–Morse lines; no lead or
claim consumes the paper. The partial products $\prod_{i<p}(1-z^{2^i})$ of the
$\pm1$ Thue–Morse series are products of the paper's form, with exponents
$a_i=2^{i-1}$, so the paper's $M$ and $f(n)$ measure the family that contains
them; the
[[downarowicz_lacroix_1998_merit_factors_morse_sequences/_index|Downarowicz–Lacroix card]]
writes the same polynomials as block products of the Thue–Morse word. The
$0/1$ form of that word, through its Mahler series, drives
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/_index|the Thue–Morse seed-transcendence route on L528]]
and
[[../wiki/research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/w_tm_witness_kill/_index|the W_TM witness-kill lead on L647]],
and [[allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit]] is
the library's general reference for such automatic sequences. What the paper
could supply is size on the unit circle:
[[erdos_1959_product/theorem_2|Theorem 2]] and
[[erdos_1959_product/theorem_3|Theorem 3]] bracket the least maximum modulus
over all exponent choices, and [[erdos_1959_product/theorem_1|Theorem 1]]
bounds the products over the exponents $1,\ldots,n$. Apart from the lower
bound of Theorem 3, which holds for every choice of exponents, these results
give no estimate for the choice $a_i=2^{i-1}$, and the paper says nothing
about the values of these series at algebraic points inside the disk, real or
2-adic, which is what both pages need.
