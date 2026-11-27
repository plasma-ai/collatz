---
name: tao_2025_quantitative_correlations_problems_prime_factors_consecutive
title: "Tao–Teräväinen (2025): Quantitative correlations and some problems on prime factors of consecutive integers"
desc: |
  States that infinitely many n have omega(n+k) <= Omega(n+k) <= Ck for every
  k, that the sum of 1/(2^p - 1) over primes is irrational, and that the
  probability that omega(n) = omega(n+1) has an asymptotic at almost all
  scales, through a two-point correlation estimate with a power-of-log saving.
  Context for the every-scale question on L534's entropy-decrement lead; not
  consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-11-25T14:39:13Z
---

# Tao–Teräväinen (2025): Quantitative correlations and some problems on prime factors of consecutive integers

[[_index|..]]

[[tao_2025_quantitative_correlations_problems_prime_factors_consecutive/remark_4_2_divisor_ratio|remark_4_2_divisor_ratio]]: Records Tao and Teräväinen's quantitative fixed-ratio asymptotic for
consecutive divisor values and its explicitly incomplete proof status.

***

Terence Tao and Joni Teräväinen, *Quantitative correlations and some problems
on prime factors of consecutive integers*. The copy read for this card is the
61-page [arXiv:2512.01739v2](https://arxiv.org/abs/2512.01739v2), dated
25 April 2026. On 6 September 2026 the arXiv record listed v2 as the latest
version. It is a preprint; no journal acceptance is claimed. The arXiv record
names arXiv's non-exclusive distribution license (arXiv:2512.01739), every other
right reserved.

Theorem 1.1 claims a proof of a conjecture of Erdős and Straus: there is
an absolute $C$ such that for infinitely many $n$,

$$
\omega(n+k)\leq\Omega(n+k)\leq Ck
$$

for every positive integer $k$, and hence $\tau(n+k)\leq2^{Ck}$. Theorem 1.3
states that $\sum_{n\geq1}\omega(n)/2^n=\sum_p1/(2^p-1)$ is irrational.

Remark 1.4 on physical/printed p.5 states a separate exact consequence: if
$a_1,a_2,\ldots$ are arbitrary natural numbers going to infinity, with no
monotonicity assumption, then

$$
\sum_n\frac{\tau(n)}{a_1\cdots a_n}
$$

is irrational. The remark credits the observation to **Przemek Chojecki using
GPT 5.4 Thinking**. It gives a short contradiction argument: rationality would
force every suitable tail after multiplication by $a_1\cdots a_n$ to be a
positive multiple of a fixed $1/q$, while Theorem 1.1 and $a_n\to\infty$ make
such a tail arbitrarily small. The source check covered the full remark and
its attribution. That check did not reconstruct Theorem 1.1 or the complete
proof chain and supplies no independent proof acceptance or
formal-verification credit.

Theorem 1.7 gives, at logarithmic-density-one scales,

$$
\mathbb P(\omega(n)=\omega(n+1))
 =\frac{1+O(\log_2^{-c}x)}{2\sqrt{\pi\log_2x}},
$$

with analogs for $\Omega$ and $\tau$ (and a separate constant in the
$\tau$ case). Theorem 1.8 gives an asymptotic count for pairs of consecutive
smooth numbers, with density
$\rho(u)\rho(v)+O(\log^{-c}x)$. The main tools are a Maynard-type
high-dimensional sieve with slowly growing dimension for Theorem 1.1 and the
quantitative two-point correlation estimate of Theorem 3.1, derived from
recent work of Pilatte and combined with probabilistic and circle-method
arguments. Remark 1.2 discusses a variant with $\log k/\log\log k$
thresholds; a footnote records later $\omega(n\pm k)\ll\log k$ refinements.

The remaining theorem and method summaries were outside the check of Remark 1.4.

Source: [arXiv v2](https://arxiv.org/abs/2512.01739v2), 25 April
2026; [version record](https://arxiv.org/abs/2512.01739) checked 2026-09-06.

**Results.**

- Theorem 1.1: there is $C>0$ such that for infinitely many
  $n$, $\omega(n+k)\leq\Omega(n+k)\leq Ck$ for all positive integers $k$;
  hence $\tau(n+k)\leq2^{Ck}$.
- Theorem 1.3: the series
  $\sum_{n\geq1}\omega(n)/2^n=\sum_p1/(2^p-1)=0.5169428\ldots$ is
  irrational.
- Remark 1.4, v2 p.5: for arbitrary natural numbers
  $a_1,a_2,\ldots\to\infty$, the series
  $\sum_n\tau(n)/(a_1\cdots a_n)$ is irrational. The source credits Przemek
  Chojecki using GPT 5.4 Thinking. Full-proof and Lean-review credit remain
  pending.
- Theorem 1.7: at logarithmic-density-one scales,
  $\mathbb P(\omega(n)=\omega(n+1))$ and its $\Omega$ analog equal
  $(1+O(\log_2^{-c}x))/(2\sqrt{\pi\log_2x})$, with a corresponding
  $\tau$ formula and its own constant.
- Theorem 1.8: for almost all scales, the density of $n\leq x$ such that $n$ is
  $x^{1/u}$-smooth and $n+1$ is $x^{1/v}$-smooth is
  $\rho(u)\rho(v)+O(\log^{-c}x)$.
- Theorem 3.1: a quantitative two-point correlation estimate for
  multiplicative functions with a small power-of-logarithm saving, in
  non-pretentious and equidistributed cases.
- [[tao_2025_quantitative_correlations_problems_prime_factors_consecutive/remark_4_2_divisor_ratio|Remark 4.2 (Section 4.5), fixed-ratio divisor
  local-limit formula]]: for fixed positive rational $a/b$ with odd numerator
  and denominator, gives the asymptotic for
  $\tau(n+1)/\tau(n)=2^m a/b$ uniformly in integer $m$ outside the exceptional
  set inherited from Theorem 1.7. The source leaves the fixed-ratio
  generalization to the reader.
- Remark 1.2: discusses a variant with $\log k/\log\log k$ thresholds and
  later $\omega(n\pm k)\ll\log k$ refinements for $2\leq k\leq n$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. The
[[../wiki/research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement/_index|tao_entropy_decrement lead]]
reads Tao's entropy decrement argument as a cross-scale mechanism that forces
scales of near-independence, and weighs beside it a release manuscript's
ordinary two-point Chowla bound with a power-of-logarithm saving at every
cutoff, noting that the log-averaged argument and its ordinary-average
descendants give cancellation only outside a set of scales of logarithmic
density zero. Theorem 3.1 here, a quantitative two-point correlation
estimate with a small power-of-logarithm saving derived from Pilatte's work,
is a member of that genre; the results the card lists after it, Theorems 1.7
and 1.8, are stated at logarithmic-density-one and almost all scales, and
whether Theorem 3.1 itself reaches every scale was not checked here. It is an
estimate for multiplicative functions, and the lead's fence records that
Collatz orbit data has no analog of the multiplicative transport such
arguments lean on. Separately, Theorem 1.3's irrationality of
$\sum_p1/(2^p-1)$ sits beside the library's irrationality results for values
of power series at rational points, such as
[[tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919)]]
and [[bell_bugeaud_coons_2015_mahler_numbers/_index|Bell–Bugeaud–Coons (2015)]].
No corpus page cites the paper.
