---
name: konyagin_1994_minimum_modulus_random_trigonometric_polynomials_coefficients
title: "Konyagin (1994): On the minimum modulus of random trigonometric polynomials with coefficients ±1"
desc: |
  Proves that a random plus-minus-one trigonometric polynomial with n terms
  has, with probability tending to one, minimum modulus at most n to the
  power minus one half plus epsilon, for every fixed epsilon > 0.
  Random-model context for the boundary behavior of the parity series of
  the generating-function lane's Probe D.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:18:11Z
---

# Konyagin (1994): On the minimum modulus of random trigonometric polynomials with coefficients ±1

[[_index|..]]

[[konyagin_1994_minimum_modulus_random_trigonometric_polynomials_coefficients/theorem_1|theorem_1]]: Konyagin's theorem that for every eps > 0 the probability that a random
trigonometric polynomial with n independent uniform plus-or-minus-one
coefficients has minimum modulus on the circle greater than n^(-1/2+eps)
tends to zero as n tends to infinity.

***

Konyagin, S. V., On the minimum modulus of random trigonometric polynomials with
coefficients {$\pm1$}. Mat. Zametki 56 (3) (1994), 80-101, 158. The file
prints "© С.В. Конягин 1994", the author's copyright line, in the footer of its
first page (read from the text layer) and no license wording on any of its 22
pages, and the hosting site's terms of use state that its materials "are fully
copyrighted by Steklov Mathematical Institute, Russian Academy of Sciences,
and/or by other copyright holder" and that reproduction or republication
"requires written permission of the copyright holder"
(https://www.mathnet.ru/php/agreement.phtml?option_lang=eng, read 2026-10-02),
every other right reserved.

Konyagin studies P_n(u), the probability that the random polynomial
T(x) = sum_{j<n} xi_j exp(ijx), with independent coefficients xi_j each
equal to +1 or -1 with probability 1/2, satisfies min_{x in T} |T(x)| > u.
Theorem 1 (p. 80) states that for every ε > 0, P(n^{-1/2+ε}) → 0 as
n → ∞, so for all but a vanishing proportion of sign choices the minimum
modulus is at most n^{-1/2+ε}. The introduction (p. 80) recalls Littlewood's
conjecture that P(ε n^{1/2}) → 0 for every ε > 0, Kashin's proof of it in
the form P(n^{1/2}(log n)^{-1/3}) → 0, and A. M. Odlyzko's unpublished
result P(n^{1/3+ε}) → 0 and conjecture that most such
polynomials satisfy min |T(x)| < n^{-1/2+ε}, which Theorem 1 proves. The
proof (pp. 80--101), for 0 < ε < 1, looks at the points 2πκ/k with k a
prime near n^{1-ε/(5r)}, shows by Taylor's formula that a suitable event for
T and its first r-1 derivatives at such a point forces a small value nearby
(Lemma 1.1, p. 82), estimates the probabilities of these events and of
their pairwise intersections through characteristic functions (Sections 2
and 3, Lemmas 3 and 3', pp. 96 and 100), and concludes by the second moment
method (pp. 100--101). The paper is written in Russian.

Read status: claims checked for Theorem 1, the setting and statement read
clause by clause on the print; the proof outline was followed, and the
estimates of Sections 2 and 3 were not checked step by step.

Source: <https://www.mathnet.ru/eng/mzm2261>.

**Results.**

- [[konyagin_1994_minimum_modulus_random_trigonometric_polynomials_coefficients/theorem_1|Theorem 1 (p. 80)]]: For every ε > 0, P(n^{-1/2+ε}) → 0 as n → ∞, i.e.
  a random ±1 trigonometric polynomial with n terms has
  min_x |T(x)| ≤ n^{-1/2+ε} with probability tending to 1.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Random-model context only for
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/parity_series_probe/_index|Probe D, the parity-series door]].
The door attaches to each orbit the series pi_n(z) = sum_k (a_k mod 2) z^k,
reduces the absence of divergent orbits to every pi_n being rational, that is,
to no pi_n having a natural boundary on the unit circle, and records no handle
on the boundary behavior of a specific pi_n. Theorem 1 describes the size of a
polynomial with independent random signs on the unit circle: its minimum
modulus is at most n^{-1/2+ε} for all but a vanishing proportion of sign
choices. It treats finite sums whose ±1 coefficients are drawn independently,
not the {0, 1} coefficients of a deterministic parity word, and it says
nothing about natural boundaries or analytic continuation; it is a comparison
point for how a truncated parity series might behave on the circle under a
random model, and no claim consumes it.
