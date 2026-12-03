---
name: vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1
title: 'Theorem 5.1: an explicit bound for sums of e(a b^n/m) with recursive constants'
desc: |
  For m with prime factors in a finite set P, gcd(a, m) = 1 and every k >= 0
  and N >= 1, the sum of e(a b^n/m) over n <= N is at most
  (A_k m^(alpha_k) N^(gamma_k) + B_k m^(-alpha_k) N^(nu_k)) (1 + log m)^(2^-k),
  alpha_k = 1/(2^(k+2) - 2), with gamma_k, nu_k, A_k, B_k given by explicit
  recursions.
tags: []
sources:
- Joseph Vandehey, Differencing methods for Korobov-type exponential sums,
  arXiv:1606.07911v1, Theorem 5.1, Lemma 4.2 and display (3).
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T23:22:46Z
---

# Theorem 5.1: an explicit bound for sums of e(a b^n/m) with recursive constants

[[vandehey_2016_differencing_methods_korobov_type_exponential_sums/_index|Source digest]]

***

## Statement

Let b ≥ 2 be an integer and P = {p_1, …, p_s} a finite set of primes prime to
b. Put Q = p_1⋯p_s and C_(P,α) = Π_i p_i^α/(p_i^α − 1) for α > 0 (Lemma 4.2).
Let M = M(P) be the product of the powers p_i^(β_i) that exactly divide
b^(2·ord(b, Q)) − 1, where ord(b, Q) is the order of b mod Q (display (3)).
For every positive integer m whose prime factors lie in P, every integer a
with gcd(a, m) = 1, every integer k ≥ 0 and every integer N ≥ 1,

|Σ_(n ≤ N) e(a b^n/m)| ≤ (A_k m^(α_k) N^(γ_k) + B_k m^(−α_k) N^(ν_k))(1 + log m)^(2^(−k)),

where α_k = 1/(2^(k+2) − 2), γ_0 = 0, ν_0 = 1, A_0 = 1, B_0 = M, and for
k ≥ 1, with α = α_(k−1), γ = γ_(k−1), ν = ν_(k−1), A = A_(k−1) and
B = B_(k−1):

- γ_k = (1 + γ + αν)/(2(1 + α));
- ν_k = (1 + ν)/2 + (1 + γ − ν)α/(2(1 + α));
- A_k^2 = 2^(s+2) Q (A + B) C_(P,α) + 2Q + 2AM C_(P,1+α);
- B_k^2 = 2^(1+α) B M Q^α C_(P,1−α).

The sum runs over 1 ≤ n ≤ N with no restriction of N to one period of b
mod m.

For b = 2 and P = {3}: s = 1, Q = 3, the order of 2 mod 3 is 2, and
2^4 − 1 = 15 is divisible by 3 exactly once, so M = 3 and
C_(P,α) = 1/(1 − 3^(−α)).

## Proof and read status

The case k = 0 is the paper's Lemma 2.3, from Korobov's bound over one
period, and Proposition 4.1 is the induction step. Claims checked against the
HTML rendering of the arXiv version and against the page images of its PDF
(pages 13 and 14, with Lemma 4.2 on page 9 and display (3) on page 4); no
proof was read. The specialization to b = 2 and P = {3} is computed here from
display (3).

## Corpus use

[[../wiki/research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|Theorem 9.1
of the entropy route imports this bound for b = 2 and m a power of 3]], with
N = 2·3^327501, the number of block labels, and k from 0 to 12, to bound each
Fourier factor of its block law below e^(−19). At every conductor where the
bound is used, from 327503 up, this N is at most a third of the period of 2. The recursions and the values Q = 3, M = 3 and
s = 1 that the route's page quotes agree with the statement above. The
route's certificate rests on the bound as stated; its proof is not verified
here, so the routing theorem is conditional on it.
