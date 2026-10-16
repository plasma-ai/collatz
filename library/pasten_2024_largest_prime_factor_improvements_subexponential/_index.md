---
name: pasten_2024_largest_prime_factor_improvements_subexponential
title: "Pasten (2024): The largest prime factor of n^2+1 and improvements on subexponential ABC"
desc: |
  Proves unconditionally that the largest prime factor of n^2+1 is at least a
  constant times (log log n)^2/log log log n, through a lower bound on its
  radical, and improves the subexponential ABC bounds to
  log c <= exp(kappa sqrt((log R) log log R)) up to a factor 1/eta or q.
  Context for the abc reading of a cycle cell's equation 3^K + Delta = 2^A.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:43:12Z
---

# Pasten (2024): The largest prime factor of n^2+1 and improvements on subexponential ABC

[[_index|..]]

[[pasten_2024_largest_prime_factor_improvements_subexponential/corollary_1_5|corollary_1_5]]: States that for an absolute kappa > 0 the largest prime factor of xy(x+y)
is at least kappa (log_2 y)^2/log_3 y as x < y vary over coprime positive
integers, which at x = 1 bounds the largest prime factor of n(n+1).

[[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_1|theorem_1_1]]: States that for some constant kappa > 0 the largest prime factor of n^2+1
is at least kappa (log_2 n)^2/log_3 n as n grows.

[[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_2|theorem_1_2]]: States that for some constant kappa > 0 the radical of n^2+1 is at least
exp(kappa (log_2 n)^2/log_3 n) as n grows.

[[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_4|theorem_1_4]]: States that for coprime a+b=c with R=rad(abc), log c is at most
eta^{-1}exp(kappa sqrt((log R)log_2 R)) when a <= c^{1-eta}, and at most
q exp(kappa sqrt((log R)log_2 R)) with q the least of P(a), P(b), P(c).

***

Pasten, Hector, The largest prime factor of {$n^2+1$} and improvements on
subexponential {$ABC$}. Invent. Math. 236 (2024), no. 1, 373--385.
https://doi.org/10.1007/s00222-024-01244-6. The copy read for this card is
arXiv:2312.03566v1 (10 pages); page locators below are its pages. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:2312.03566),
every other right reserved.

Pasten proves (Theorem 1.1, p. 1) that the largest prime factor P(n^2+1) exceeds
kappa*(log_2 n)^2/log_3 n for some constant kappa>0, nearly the square of the
previously sharpest bound, which was Chowla's 1934 estimate P(n^2+1) >=
kappa*log_2 n refined only by a log_3 n/log_4 n factor from linear forms in
logarithms. This follows from Theorem 1.2 (p. 1), a lower bound rad(n^2+1) >=
exp(kappa*(log_2 n)^2/log_3 n) on the radical. The proof joins estimates from
linear forms in logarithms to the author's earlier bounds for the ABC conjecture
obtained from Shimura curves: primes with large exponent in n^2+1 are separated
from those with small exponent, an elliptic curve is attached to each n, and the
Shimura-curve bounds control the number of large-exponent prime divisors. The
same technique yields Theorem 1.4 (p. 2), improving the subexponential ABC
bounds of the author and of Stewart-Yu to log c <= eta^{-1} exp(kappa*sqrt((log
R) log_2 R)) when a <= c^{1-eta}, and log c <= q*exp(kappa*sqrt((log R) log_2
R)) with R = rad(abc); the paper notes that the second is the first improvement
on Stewart and Yu's Theorem 2 in more than two decades. Corollary 1.5 (p. 3)
gives P(xy(x+y)) >= kappa*(log_2 y)^2/log_3 y, with an absolute kappa>0, as x <
y vary over coprime positive integers. Taking x = 1 and y = n in Corollary 1.5
gives P(n(n+1)) >= kappa*(log_2 n)^2/log_3 n for all large n.

Source: <https://arxiv.org/abs/2312.03566v1>.

**Results.**

- [[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_1|Theorem 1.1]] (p. 1): there is $\kappa>0$ with
  $P(n^2+1)\ge\kappa(\log_2n)^2/\log_3n$ as $n$ grows, where $P$ is the
  largest prime factor.
- [[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_2|Theorem 1.2]] (p. 1): there is $\kappa>0$ with
  $\operatorname{rad}(n^2+1)\ge\exp(\kappa(\log_2n)^2/\log_3n)$ as $n$ grows.
- [[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_4|Theorem 1.4]] (p. 2): for coprime $a+b=c$ and
  $R=\operatorname{rad}(abc)$, $\log c\le\eta^{-1}\exp(\kappa\sqrt{(\log R)\log_2R})$
  when $a\le c^{1-\eta}$ for a number $\eta>0$, and
  $\log c\le q\exp(\kappa\sqrt{(\log R)\log_2R})$ with
  $q=\min\{P(a),P(b),P(c)\}$, each with an absolute $\kappa>0$.
- [[pasten_2024_largest_prime_factor_improvements_subexponential/corollary_1_5|Corollary 1.5]] (p. 3): there is an absolute
  $\kappa>0$ with $P(xy(x+y))\ge\kappa(\log_2y)^2/\log_3y$ as $x<y$ vary
  over coprime positive integers; with $x=1$, $y=n$ this bounds $P(n(n+1))$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context in the abc direction, not a consumed result. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider/_index|abc_strip_collapse_rider lead]]
reads a plus-oriented cycle cell's equation 3^K + Delta = 2^A as an abc triple
with radical 6 rad(Delta): abc at a fixed quality would give
Delta >= c_eta (2^A)^(1-eta) and collapse the cell's strip, but with no
explicit c_eta, and the lead's published anchor is
[[rozier_2023_abc/_index|Rozier (2023)]], an abc-conditional lower bound for
one restricted family of parity words. This paper's
[[pasten_2024_largest_prime_factor_improvements_subexponential/theorem_1_4|Theorem 1.4]]
is unconditional and holds for every coprime triple, the cell's among them,
but its bounds are subexponential. At the cell, c = 2^A is a power of 2, so
q <= 2 in item 2, and the bound log c <= 2 exp(kappa sqrt((log R) log_2 R))
with R = 6 rad(Delta) gives only rad(Delta) >= exp(kappa' (log A)^2/log log A)
for large A, a reading made here and not stated in the paper; that is far
below the power of 2^A the strip collapse needs. The paper removes the abc
premise from neither the lead nor Rozier's theorem. Its statements are claims
checked on their pages, the proofs read for structure only.
