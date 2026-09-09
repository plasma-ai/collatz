---
name: library/berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/proposition_2
title: "Proposition 2: the Morse–Hedlund recurrence formula for Sturmian words"
desc: |
  Proposition 2 (author copy, page 3), attributed to Morse and Hedlund:
  for any Sturmian word of slope alpha the recurrence function is piecewise
  affine, R_alpha(n) = n − 1 + q_k(alpha) + q_{k−1}(alpha) for every
  integer n with q_{k−1}(alpha) <= n <= q_k(alpha) − 1, the q_k the
  continuants of alpha with q_{−1} = 0, q_0 = 1.
tags: []
sources: []
created: 2026-09-09T17:55:09Z
updated: 2026-09-09T17:55:09Z
---

# Proposition 2: the Morse–Hedlund recurrence formula for Sturmian words

[[library/berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/_index|Source digest]]

## Statement

Setting (Section 2, pages 2–3 of the author copy). For an infinite word
u over a finite alphabet, L_u(n) is the set of its factors of length n;
u is Sturmian if |L_u(n)| = n + 1 for each n >= 0. Writing w_u(q, n) for
the minimal number of symbols u_k with k >= q which have to be inspected
for discovering the whole set L_u(n) from the index q, the recurrence
function is R_u(n) := max{w_u(q, n) : q in N}; any factor of length
R_u(n) of u contains all the factors of length n of u, and R_u(n) is the
smallest integer with this property. Any Sturmian word is uniformly
recurrent, and its recurrence function only depends on the slope alpha,
whence the notation R_alpha(n). For the irrational
alpha = [m_1, m_2, ..., m_k, ...] the continuant q_k(alpha) is the
denominator of the rational [m_1, ..., m_k], with q_{−1} = 0, q_0 = 1
and q_k = m_k q_{k−1} + q_{k−2} for k >= 1. For integers a <= b the paper
writes a double-bracketed interval for the integers n with a <= n <= b.

Proposition 2 [Morse and Hedlund] [9] (page 3). For any Sturmian word of
slope alpha, the recurrence function n -> R_alpha(n) is piecewise affine
and satisfies

    R_alpha(n) = n − 1 + q_k(alpha) + q_{k−1}(alpha)

for any integer n with q_{k−1}(alpha) <= n <= q_k(alpha) − 1.

## Proof and use

**Read status: claims checked; proof not in this paper.** The statement
and the definitions were read on the page images of pages 2–3 of the
author copy (SHA-256 `4163ecbc…`, identified on the source digest). The
paper states the proposition as a known result of Morse and Hedlund,
citing their *Symbolic dynamics II. Sturmian trajectories* (1940), and
gives no proof; none is verified here, and the LNCS version of record
is unread.

In the corpus,
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/report|L583's
retained verification report]] (lot 2 of the pooled report on the L584
card, whose four-lot original is preserved among
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification assets]]) used the proposition as the external check of the
recurrence formula in the card under audit: with beta = 1/log_2 3 and
h', h'' the numerators of two consecutive convergents of log_2 3, which
are consecutive continuants q_{k−1}, q_k of beta, it gives
R_beta(N) = N − 1 + h'' + h' = Lambda for h' <= N < h'', the report's
Lambda = N + h'' + h' − 1. The claim rows themselves import the formula
from L346's lemma package as the Morse–Hedlund recurrence function.
Cautions: the interval is q_{k−1} <= n <= q_k − 1, closed at q_{k−1} and
open at q_k, in the paper's own continuant indexing with q_0 = 1; the
formula holds for every Sturmian word of the slope, irrespective of
intercept, and R_alpha(n) means that every factor of that length
contains all factors of length n, the reading the report's occurrence
step relies on. No claim consumes the proposition from this paper.
