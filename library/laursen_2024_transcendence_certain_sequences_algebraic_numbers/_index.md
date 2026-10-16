---
name: laursen_2024_transcendence_certain_sequences_algebraic_numbers
title: "Laursen (2024): Transcendence of certain sequences of algebraic numbers"
desc: |
  Irrationality and transcendence criteria for series of reciprocals of
  algebraic numbers in a fixed number field under doubly exponential growth,
  extending Erdős's criterion through Schmidt's Subspace Theorem. Context in
  the Subspace-theorem method family for tape-seed and digit-expansion
  irrationality; nothing consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Laursen (2024): Transcendence of certain sequences of algebraic numbers

[[_index|..]]

[[laursen_2024_transcendence_certain_sequences_algebraic_numbers/laursen_2024_transcendence_certain_sequences_algebraic_numbers.pdf|laursen_2024_transcendence_certain_sequences_algebraic_numbers.pdf]]: ...

***

Mathias L. Laursen, Transcendence of certain sequences of algebraic numbers.
Research in Number Theory 10:70 (2024). arXiv:2308.15302,
doi:10.1007/s40993-024-00553-2.

The paper extends the Erdos irrationality criterion for sequences (Theorem 1.1:
a_n >= n^{1+eps} increasing with limsup a_n^{2^{-n}} = infinity implies sum
1/(a_n c_n) is irrational for all positive integer c_n) from integers to
algebraic numbers lying in a fixed number field. Theorem 1.4 handles positive
integers a_n with algebraic b_n written as integer combinations of fixed
elements x_1,...,x_D of a number field K of degree d >= 2, giving irrationality
of the sequence a_n/b_n when limsup a_n^{(dy/(1-beta)+1)^{-n}} = infinity and
transcendence under the analogous condition with d^2 y; Theorem 1.6 shifts the
arithmetic information back onto a_n at the cost of a more technical
hypothesis. The engine is Schmidt's Subspace Theorem, which excludes nearly all
algebraic numbers as values of the sum and leaves only values in a fixed number
field, handled in the manner of Andersen-Kristensen. For sequences in one
number field the results improve Andersen-Kristensen's Theorem 1.3 by allowing
non-integral elements, weakening the condition that the house equal |a_n| and
weakening the limsup thresholds. At d = 1 they give Corollary 7.1, which also
follows from Hancl's Theorem 1.2; Section 7 notes that Theorem 1.2 is slightly
stronger there and asks (Question 7.2) whether its larger b_n can be allowed.

Source: <https://arxiv.org/abs/2308.15302>. The file prints "© The Author(s)
2024. This article is licensed under a Creative Commons Attribution 4.0
International License" on p. 1, with the license URL
http://creativecommons.org/licenses/by/4.0/: the Creative Commons Attribution
4.0 license.

**Results.**

- Theorem 1.1 (Erdos, quoted): If a_n is increasing with a_n >= n^{1+eps} and
  limsup a_n^{2^{-n}} = infinity, the sequence is irrational.
- Theorem 1.2 (Hancl, quoted): Transcendence criterion for ratios a_n/b_n of
  positive integers under a (3+gamma)^{-n} limsup condition.
- Theorem 1.3 (Andersen-Kristensen, quoted): Irrationality and transcendence for
  sequences of algebraic integers of bounded degree d, with limsup exponents
  built from products of (d^i+d)^{-1}.
- Theorem 1.4: For positive integers n^{1+eps} <= a_n <= a_{n+1}, and non-zero
  b_n = sum b_{i,n} x_i with b_{i,n} integers and x_1,...,x_D fixed in a number
  field K of degree d >= 2, where for large n |b_n| <= a_n^beta 2^{log_2^alpha
  a_n} with 0 <= beta < eps/(1+eps), |b_{i,n}| <= a_n^y 2^{log_2^alpha a_n}
  with 0 < alpha < 1 <= y, and Re(zeta b_n) > 0 for a fixed complex zeta, the
  sequence a_n/b_n is irrational if limsup a_n^{(dy/(1-beta)+1)^{-n}} =
  infinity and transcendental with d^2 y in place of dy.
- Theorem 1.6: Variant of Theorem 1.4 in which a_n itself is an integer
  combination of the fixed elements x_1,...,x_D of K and b_n is a positive
  integer, so the arithmetic information sits in a_n.
- Remark 1.5: The positivity hypothesis (Re(zeta b_n) > 0) is used only to keep
  the partial sums from repeating a value infinitely often and can be replaced
  by any hypothesis with that effect.

## Bears on

**Bears on.** The corpus attacks the irrationality of the 2-adic tape seed on
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|L527's Tschakaloff ramp-seed lead]],
and carries the Subspace-theorem method for digit expansions in
[[adamczewski_bugeaud_2007_digit_complexity/_index|Adamczewski–Bugeaud (2007)]]
and for approximation by S-units in
[[corvaja_zannier_2004_powers_algebraic_number/_index|Corvaja–Zannier (2004)]].
This paper belongs to that method family: Schmidt's Subspace Theorem turns fast
growth into irrationality or transcendence of the series of 1/(x_n c_n), for
every choice of positive integers c_n, when the x_n lie in one number field.
That is context and a possible technique for a seed or digit-expansion
irrationality argument, not a consumed result: its criteria are Archimedean and
need doubly exponential growth (a limsup of a_n raised to a c^{-n} power), while
the ramp seed is a 2-adic number whose candidate irrationality proof runs
through a 2-adic Tschakaloff lemma, and no statement here concerns a 2-adic
series or a parity word. No claim or lead cites the source.
