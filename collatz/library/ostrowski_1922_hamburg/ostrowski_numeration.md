---
name: library/ostrowski_1922_hamburg/ostrowski_numeration
title: "Ostrowski numeration (carrier form: Allouche-Shallit Theorem 3.9.1)"
desc: |
  Ostrowski's numeration system, unread in the paper and recorded in its
  carrier form, Theorem 3.9.1 of Allouche-Shallit (page 106): for an
  irrational alpha with convergent denominators q_n, every non-negative
  integer N is uniquely N = sum_{0 <= i <= j} b_i q_i with 0 <= b_0 < a_1,
  0 <= b_i <= a_{i+1} for i >= 1, and b_i = a_{i+1} forcing b_{i-1} = 0;
  equivalently b_0 q_0 + ... + b_i q_i < q_{i+1} for every i.
tags: []
sources: []
created: 2026-09-09T20:48:36Z
updated: 2026-09-09T20:48:36Z
---

# Ostrowski numeration (carrier form: Allouche-Shallit Theorem 3.9.1)

[[library/ostrowski_1922_hamburg/_index|Source digest]]

## Statement

Not read in the source: the paper is held on the source card, where
its greedy expansion of an integer in the convergent denominators is
located as the unlabeled display (1) on page 78, with the digit bound
b^{(e)} <= a_{i_e+1} on page 80, neither checked clause by clause
against the carrier statement below; the paper's own statement of
uniqueness and of the carry condition was not located. The statement
below is Theorem 3.9.1 of the held
[[library/allouche_shallit_2003_automatic_sequences/_index|Allouche–Shallit
(2003)]], page 106, whose notes on page 126 say "Theorem 3.9.1 is due to
Ostrowski [1922]".

Setting (page 106). Every irrational real number alpha has a unique
infinite simple continued fraction alpha = [a_0, a_1, a_2, ...]; with
p_{-2} = 0, p_{-1} = 1, q_{-2} = 1, q_{-1} = 0 and
p_n = a_n p_{n-1} + p_{n-2}, q_n = a_n q_{n-1} + q_{n-2} for n >= 0,
p_n/q_n = [a_0, a_1, ..., a_n].

THEOREM 3.9.1. Let alpha be an irrational real number, and let
(q_n)_{n >= 0} be the sequence of the denominators of the convergents to
the continued fraction for alpha. Then every non-negative integer N can
be represented uniquely in the form

    N = sum_{0 <= i <= j} b_i q_i,

where the b_i are integers satisfying the following three conditions:

1. 0 <= b_0 < a_1.
2. 0 <= b_i <= a_{i+1} for i >= 1.
3. For i >= 1, if b_i = a_{i+1} then b_{i-1} = 0.

The proof (pages 106–107) invokes the book's Theorem 3.1.1 and shows
that the three conditions are equivalent to the inequality

    b_0 q_0 + b_1 q_1 + ... + b_i q_i < q_{i+1}    (3.33)

for every i, and ends there. That the integers 0 <= N < q_{m+1} are
exactly those whose digits vanish above index m is this card's
deduction from (3.33) (the digits are non-negative and q_j >= q_{m+1}
for j > m), not a sentence of the carrier; it is the form L187's proof
uses below.

## Proof and use

**Read status: unread in the source.** The paper's own statement and
proof were not read; its display (1) on page 78 is located on the source
card, not checked here. The carrier statement was read clause by clause on
the page image of page 106 of the held Allouche–Shallit PDF, and its
proof with (3.33) on the text layer of pages 106–107; that proof is not
verified here.

[[theory/g0_cycles/L187_rung_sum_completeness/_proof|L187's proof]]
(tier 0) consumes the system for theta = log_2 3 as "every integer
0 < b < q_{m+1} has a unique representation b = sum_{j=0}^{m} c_j q_j
with 0 <= c_0 <= a_1 - 1, 0 <= c_j <= a_{j+1} for j >= 1, and
c_j = a_{j+1} forcing c_{j-1} = 0", citing Ostrowski 1922 with
Rockett–Szüsz and Allouche–Shallit ch. 3; this agrees with Theorem 3.9.1
restricted by (3.33) to digits of index at most m. The identity
E(b) = b theta - sum_j c_j p_j = sum_j c_j (q_j theta - p_j) and the
recurrence beta_{j+1} = beta_{j-1} - a_{j+1} beta_j that the proof uses
next are its own elementary steps, not part of this theorem.
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_proof|L188's proof]]
uses the same digits through L187.
