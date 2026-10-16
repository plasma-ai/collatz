---
name: atherfold_2025_almost_sure_bounds_weighted_sums_rademacher
title: "Atherfold (2025): Almost sure bounds for weighted sums of Rademacher random multiplicative functions"
desc: |
  For a Rademacher random multiplicative function f, almost surely the sum of
  f(n)/sqrt(n) over n <= x is O((log log x)^(3/4+eps)) and, for arbitrarily
  large x, at least of order (log log x)^(-1/2) in size, with a sharper bound
  over n having a prime factor above sqrt(x). Thin random-model context for
  the multiplicative-function genre of Tao's discrepancy and correlation work.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Atherfold (2025): Almost sure bounds for weighted sums of Rademacher random multiplicative functions

[[_index|..]]

[[atherfold_2025_almost_sure_bounds_weighted_sums_rademacher/atherfold_2025_almost_sure_bounds_weighted_sums_rademacher.pdf|atherfold_2025_almost_sure_bounds_weighted_sums_rademacher.pdf]]: ...

***

Christopher Atherfold, Almost sure bounds for weighted sums of Rademacher random
multiplicative functions. arXiv preprint (2025). arXiv:2501.11076,
doi:10.48550/arXiv.2501.11076. The arXiv record
(https://arxiv.org/abs/2501.11076, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

The copy read for this card is arXiv:2501.11076v4 (3 February 2026), whose
printed title omits "random" ("Almost sure bounds for weighted sums of
Rademacher multiplicative functions"). Here f is a Rademacher random
multiplicative function: independent signs f(p) = +-1 on the primes, extended
multiplicatively to the squarefree integers and equal to 0 on the others. With
M_f(x) = sum_{n <= x} f(n)/sqrt(n), Theorem 1 (p. 2) proves that for every
eps > 0, almost surely M_f(x) << (log log x)^(3/4+eps). Theorem 2 (p. 3)
proves that for every eps > 0, almost surely the sum of f(n)/sqrt(n) over
n <= x with largest prime factor P(n) > sqrt(x) is << (log log x)^(1/4+eps);
the author conjectures this bound is sharp and states that the bound of
Theorem 1 is not. Theorem 3 (p. 3) proves that there exist arbitrarily large
x with |M_f(x)| >> (log log x)^(-1/2). The abstract contrasts this with the
Steinhaus case, attributing the difference to the size of the Rademacher
Euler product, which lets the multiplicative chaos term dominate.

Source: <https://arxiv.org/abs/2501.11076v4>.

## Bears on

**Bears on.** Indirect and thin: a random-model baseline for the
multiplicative-function genre the corpus reads as context, not a consumed
result. The [[tao_2016_erdos_discrepancy/_index|Erdős discrepancy card]]
records Tao's theorem as a constraint on orbit-word models, proved through
stochastic completely multiplicative functions and logarithmically averaged
correlation estimates, and
[[../wiki/research/g2_divergence/div/corset_pivot_enemy_form_l534/leads/tao_entropy_decrement/_index|L534's entropy-decrement lead]]
takes Tao's logarithmically averaged Chowla argument as the shape of a
cross-scale mechanism forcing entry sparsity. This paper gives only the
almost-sure size of the weighted partial sums M_f(x) of one random model. It
proves no correlation estimate and no statement about a deterministic
sequence, and its model is multiplicative by construction, the structure whose
Collatz analogue that lead's fence records as missing. No claim or lead cites
it.
