---
name: stephan_2026_exponent_half_complexity/theorem_c
title: "Theorem C: the steering word's complexity exceeds Ck(log k)^η infinitely often"
desc: |
  With (3/2)^n = m_n + ε_n, m_n the nearest integer, and p_T(k) the subword
  complexity of T = (2m_{n+1} − 3m_n), for every real η < 1/2 and every real
  C, p_T(k) > Ck(log k)^η for infinitely many k; page 2. An infinitely-often
  bound, incomparable with the all-large-k Theorem 1.1 of the steering paper.
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T14:39:13Z
---

# Theorem C: the steering word's complexity exceeds Ck(log k)^η infinitely often

[[stephan_2026_exponent_half_complexity/_index|Source digest]]

***

## Statement

Setting (p. 2), as in the steering-word paper: m_n is the nearest integer to
(3/2)^n, ε_n = (3/2)^n − m_n, T = (2m_{n+1} − 3m_n)_{n≥0} the steering word and
p_T(k) its number of distinct length-k factors.

**Theorem C** (p. 2). For every real η < 1/2 and every real C,
p_T(k) > Ck(log k)^η for infinitely many k.

The paper notes (p. 2) that this is equivalent to
limsup_k p_T(k)/(k(log k)^η) = +∞. The Lean statement is for the word
t_n = 2m_{n+1} − 3m_n with m_n the rounded value of (3/2)^n (Appendix A, p. 10).

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause in the text layer of p. 2, and §7 (pp. 9–10) for its
structure. Proof pointer: a bound p_T(k) ≤ ck(log k)^u with u < 1/2 gives,
along a doubling sequence of lengths, repetitions whose positions (a_n, c_n)
satisfy |ε_c − ε_a| ≤ (3^c)^-ε by the contraction lemma of the steering-word
paper; the kernel points (3^c, 2^s 3^a, 2^c M) of pairs with a large gap lie on
a bounded number of planes or in O(ε^-2(1 + log ε^-1)) intervals by one
application of Theorem 4.2 to all weight classes at once (Proposition 7.1),
and the small gaps fall to a two-variable system (Proposition 7.2), so that
the count N ≤ N^(2v + o(1)) with 2v < 1 is impossible. The paper reports the
Lean proof `SteeringWord.frequently_lt_complexity_half`; nothing was built
here, and [[stephan_2026_exponent_half_complexity/_index|the source card]]
gives the repository and its toolchain.

Relation to the qualitative theorem:
[[stephan_2026_steering_word_complexity/theorem_1_1|the steering paper's
Theorem 1.1]] gives p_T(k)/k → ∞ along all k; Theorem C gives the larger
growth k(log k)^η only along infinitely many k, so neither statement implies
the other. Theorem C, if correct, answers, for every exponent below 1/2, the
steering paper's Problem 5.2 (v4, p. 13), which asks for
p_T(k) ≥ k(log k)^δ for infinitely many k. Cautions: the bound is
ineffective; it concerns the orbit of 1, not Z-numbers, and settles no
instance of
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's
question]]; the manuscript is unrefereed.
