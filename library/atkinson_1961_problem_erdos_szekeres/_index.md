---
name: atkinson_1961_problem_erdos_szekeres
title: "Atkinson (1961): On a problem of Erdős and Szekeres"
desc: |
  Sharpens the Erdos-Szekeres upper bound on the least possible maximum over
  the unit circle of a product of factors 1 - z^{a_k}: its logarithm is at
  most about the square root of n times log n, through a one-sided bound of
  log|1 - e^{i theta}| by a weighted cosine sum. A possible technique for the
  cosine and Dirichlet-kernel products of L568's digit-fiber count lead.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:43:12Z
---

# Atkinson (1961): On a problem of Erdős and Szekeres

[[_index|..]]

[[atkinson_1961_problem_erdos_szekeres/inequality_5|inequality_5]]: Atkinson's upper bound for the Erdős–Szekeres quantity: the least possible
maximum f(n) over the unit circle of a product of n factors 1 - z^(a_k)
satisfies log f(n) <= n^(1/2)((1/2) log n + 4 log 2).

[[atkinson_1961_problem_erdos_szekeres/lemma_1|lemma_1]]: For every positive integer M and real theta not a multiple of 2 pi,
log|1 - e^(i theta)| is at most minus the partial cosine sum up to M - 1
with weights (1 - m/M)^2 / m, plus M^(-2)(2M - 1) log 2.

[[atkinson_1961_problem_erdos_szekeres/lemma_2|lemma_2]]: If non-negative c_0,...,c_p, not all zero, make the cosine polynomial
with coefficients c_k non-negative everywhere, then for every positive
integer M the maximum over theta of the sum of c_k log|1 - e^(k i theta)|
is at most c_0 log M + 2M^(-1) log 2 times the sum of c_1,...,c_p.

***

Atkinson, F. V., On a problem of Erdős and Szekeres. Canad. Math. Bull. 4
(1961), 7-12.

For positive integers a_1 <= ... <= a_n let M(a_1,...,a_n) be the maximum over
real theta of the product of |1 - exp(a_k i theta)| and f(n) the greatest lower
bound of M over all such choices; the paper quotes from Erdos and Szekeres that
g(n) = log f(n) satisfies g(n) = o(n) as n -> infinity and g(n) >= (1/2)
log(2n) (p. 7, (3) and (4)). The note improves the upper bound to
g(n) <= n^{1/2}((1/2) log n + 4 log 2) (p. 7, (5)). Grouping equal exponents,
the paper rewrites g(n) through N(c_1,...,c_p), the maximum over theta of
sum c_k log|1 - e^{k i theta}| (p. 8, (6)); the Fourier series of
log|1 - e^{i theta}| suggests choosing the c_k so that the cosine polynomial
j(phi) = sum c_k cos(k phi) has its minimum as large as possible. Since that
series is not absolutely convergent, Lemma 1 (pp. 8-10) replaces it by a
partial sum with weights (1 - m/M)^2, and Lemma 2 (pp. 10-11) bounds
N(c_1,...,c_p) whenever c_0 + j is non-negative. With the Fejer coefficients
c_k = p + 1 - k this gives g(p(p+1)/2) <= (1/2)(p+1)(log p + 2 log 2), and
subadditivity gives (5) (p. 11). The closing remarks (§6, pp. 11-12) show,
for the triangular choice of exponents, that the logarithmic sum exceeds p/4
at some theta, so that bound is not far off for that choice; they note that
the method gives no improvement of the lower bound (4), and suggest, without a
result, a connection with the problem of the minimum of a sum of cosines,
citing P. J. Cohen.

Read status: claims checked. The statements of (5), Lemma 1 and Lemma 2 and
the deduction of (5) on p. 11 were read clause by clause against the print;
the proof of Lemma 1 was read but not checked step by step.

Source: <https://doi.org/10.4153/CMB-1961-002-5>. The file prints only the
footer "https://doi.org/10.4153/CMB-1961-002-5 Published online by Cambridge
University Press" and no copyright line; the publisher's article page shows
"Copyright © Canadian Mathematical Society 1961"
(https://www.cambridge.org/core/product/identifier/S0008439500050669/type/journal_article,
read 2026-10-02), every other right reserved.

**Results.**

- [[atkinson_1961_problem_erdos_szekeres/inequality_5|Inequality (5)]]
  (p. 7, proved p. 11): g(n) = log f(n) <= n^{1/2}((1/2) log n + 4 log 2),
  with the triangular case g(p(p+1)/2) <= (1/2)(p+1)(log p + 2 log 2).
- [[atkinson_1961_problem_erdos_szekeres/lemma_1|Lemma 1]] (pp. 8-9):
  for positive integral M and real theta not congruent to 0 mod 2 pi,
  log|1 - e^{i theta}| is at most minus the sum over m < M of
  (1 - m/M)^2 m^{-1} cos(m theta), plus M^{-2}(2M - 1) log 2.
- [[atkinson_1961_problem_erdos_szekeres/lemma_2|Lemma 2]] (p. 10):
  if c_0,...,c_p are non-negative, not all zero, and sum_{k=0}^{p} c_k
  cos(k phi) >= 0 for all real phi, then N(c_1,...,c_p) <= c_0 log M + 2M^{-1} sum_{k>=1} c_k
  log 2 for every positive integer M.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|L568's digit-fiber count lead]]
writes the transform of its digit-restricted set as a product of cosine
factors and, at its first level, as a product of Dirichlet kernels
sin(pi 2^d x)/sin(pi x), and names the resonant frequencies, where such a
product fails to be small, as the known difficulty of its estimate. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_corner_displacement/_index|corner-displacement door of L526]]
records an unprobed "Ladder Riesz phase sums" row that would import phase
estimates for a Riesz-product-like structure with frequencies 3^j 2^{K-1-j}.
The moduli of the factors of such products are built from terms
|1 - e^{i theta}|.
[[atkinson_1961_problem_erdos_szekeres/lemma_1|Lemma 1]] bounds
log|1 - e^{i theta}| above, for every theta not a multiple of 2 pi, by minus
a partial cosine sum with weights (1 - m/M)^2/m plus M^{-2}(2M - 1) log 2, and
[[atkinson_1961_problem_erdos_szekeres/lemma_2|Lemma 2]] adds these bounds
over factors 1 - z^k with multiplicities c_k whenever some constant term
makes the cosine polynomial with coefficients c_k non-negative, a bound on
the maximum over theta. Both are one-sided upper bounds: they give no lower
bound for a factor in a denominator, no estimate of a sum over frequencies
along an orbit, and no control at the resonant frequencies. No claim or lead
cites the source.
