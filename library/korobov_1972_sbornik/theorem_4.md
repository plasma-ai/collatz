---
name: korobov_1972_sbornik/theorem_4
title: "Theorem 4: the exponential-sum bound 3P^{1−γ/r²} at prime-power moduli"
desc: |
  For p prime, m = p^α, (q, p) = (a, p) = 1, α > 12β, γ = 1/(3·10⁶) and r
  defined by P^r = p^α: if 1.5 < r < α/(8β) then
  |Σ_{x=0}^{P−1} e^{2πi a q^x/p^α}| < 3P^{1−γ/r²} (Mat. Sb. 89(131) (1972),
  page 666; translation pages 671–672); β is defined by (7). The remarks after
  the proof place the threshold of nontriviality at P of order
  e^{M ln^{2/3} τ}, M ≤ 165.
tags: []
sources: []
created: 2026-09-09T20:39:32Z
updated: 2026-10-07T19:32:00Z
---

# Theorem 4: the exponential-sum bound 3P^{1−γ/r²} at prime-power moduli

[[korobov_1972_sbornik/_index|Source digest]]

***

## Statement

Setting (Russian 656 and 666 / English 661 and 671). For
m = p_1^{α_1} ⋯ p_s^{α_s} (printed p_1^{α_1} ⋯ p_1^{α_s} on English
p. 661, a misprint) with m_0 = p_1 ⋯ p_s and τ_0 the exponent to which q
belongs modulo m_0, the exponents β_1, …, β_s are defined by

    q^{(μ+1)τ_0} − 1 = u_0 p_1^{β_1} ⋯ p_s^{β_s},   (u_0, p_1 ⋯ p_s) = 1,   (7)

where μ = 1 if m ≡ 0 (2), τ_0 ≡ 1 (2) and q ≡ 3 (4), and μ = 0 otherwise;
τ and τ′ are the exponents of q modulo m and modulo m′ of (8), related by
τ = (m/m′) τ′ with τ′ = 2τ_0 or τ_0 according to (9). "From now on we will
assume that p is a prime, m = p^α and that the quantities β, τ and τ′ are
chosen in accordance with (7) and (9)" (English 671; Russian 666), so β is
the exponent of p in q^{(μ+1)τ_0} − 1.

Theorem 4. Suppose (q, p) = 1, (a, p) = 1, α > 12β, γ = 1/(3·10⁶) and
that r is defined by P^r = p^α. If 1.5 < r < α/(8β), then

    | Σ_{x=0}^{P−1} e^{2πi a q^x / p^α} | < 3 P^{1 − γ/r²}.

(Russian 666 / English 671–672.)

Remarks printed after the proof (Russian 669 / English 674–675),
without detail: for sufficiently large α the estimate, complemented by that of
Lemma 2, is nontrivial for all P greater than values comprising a very
small part of the period τ; for any fixed ε ∈ (0, 1) there are constants
γ_1 > 0 and α_0 = α_0(β, ε) such that for α > α_0 and any P > τ^ε,
|Σ_{x=0}^{P−1} e^{2πi a q^x/p^α}| < 3P^{1−γ_1 ε²}; and the smallest values
of P for which the estimate of Theorem 4 can be nontrivial are of order
e^{M ln^{2/3} τ}, where M ≤ 165 is some absolute constant. The
introduction (Russian 656 / English 661) states the same threshold as
"nontrivial when P > e^{165 ln^{2/3} τ}".

## Proof and use

**Read status: claims checked; proof not verified.** The statement, the
standing assumptions and the remarks were read on the page images of
Russian pages 656, 666 and 669 and English pages 661, 671–672 and 674–675 of
the copies (identified on the source digest); both editions print γ =
1/(3·10⁶) in the statement and the final display of the proof as |Σ| ≤ 2P
p^{−s/(5350 n²)} + P^{3/4} < 3P^{1 − 1/(3·10⁶ r²)} (Russian 669 / English 674).
The proof (Russian 666–669 / English 672–674), which chooses integers s and n
with α/(4r) − 1 < s ≤ α/(4r) and α/s − 1 ≤ n < α/s (the unnumbered display
before (27), Russian 666 / English 672) and runs through Lemma 3 and
Vinogradov's mean-value theorem (cited from [3]), was not read beyond those
lines and is not verified.

In the corpus,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's
korobov_repetend_reformulation route]] records the bound as its ceiling,
"|Σ_{x<P} e_{p^α}(a q^x)| < 3P^{1−γ/r²}, γ = 1/(3·10⁶), nontrivial only
from P ≈ e^{M(ln τ)^{2/3}}, M ≤ 165", and the P > τ^ε remark as
"3P^{1−γ₁ε²}"; the conclusion, the remarks and the hypotheses α > 12β,
1.5 < r < α/(8β) and the coprimality conditions match the print, and the
route's "edition caveat" of a γ = 1/(2·10⁶) edition matches neither 1972 edition
read.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|L527's deficit_correlation_closure route]] reads the theorem at p = 3, q = 2
(where (7) gives β = 1, since 2² − 1 = 3) as power-saving cancellation for
{a · 2^j mod 3^k} once N ≥ exp(c (k log 3)^{2/3}); that is a derived
reading of the bound and the threshold remark, not a printed statement.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's
prime_power_conductor_frontier lead]] prices the theorem as
equidistribution in the p = 3, k → ∞ regime, citing it through
Shparlinski's 2016 survey.
