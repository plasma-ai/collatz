---
name: library/stewart_1980_two_bases/theorem_1
title: "Theorem 1: two-base digit count lower bound"
desc: |
  If log a / log b is irrational then the number of digits of n differing
  from fixed digits alpha, beta in bases a and b exceeds
  log log n / (log log log n + C) - 1 for n > 25, with C effective in a, b.
tags: []
sources: []
created: 2026-09-09T15:21:55Z
updated: 2026-09-09T15:21:55Z
---

# Theorem 1: two-base digit count lower bound

[[library/stewart_1980_two_bases/_index|Source digest]]

## Statement

Let a, b and n be integers larger than 1, and let alpha and beta be
integers with 0 <= alpha < a and 0 <= beta < b. Write L_{alpha,a}(n) for the
number of digits in the canonical base-a expansion of n that differ from
alpha, define L_{beta,b}(n) likewise, and put
L_{alpha,a,beta,b}(n) = L_{alpha,a}(n) + L_{beta,b}(n).

If log a / log b is irrational then

    L_{alpha,a,beta,b}(n) > log log n / (log log log n + C) - 1

for n > 25, where C is a positive number which is effectively computable
in terms of a and b only. (Printed page 64; definitions on page 63.)

## Proof and use

**Read status: claims checked; proof not read.** The statement and its
definitions were read on the page images of the Waterloo author-institution
scan (SHA-256 `d536f176…`, identified on the source digest). The inspected
statement asserts that C is effectively computable in terms of a and b
without giving a numerical value; the proof is in Section 3, printed
pages 66–69, with its two lemmas in Section 2 on page 65 (Baker's method
with Loxton–van der Poorten), not read here; Section 4, pages 69–72,
proves Theorem 2.

The paper itself notes (page 64) that Senge and Straus's finiteness
theorem follows on taking alpha = beta = 0, since the digit sum in a base
is at least the number of nonzero digits, and that the irrationality
hypothesis is necessary: with a^r = b^s the integers a^{rm} have
L_{0,a,0,b}(n) = 2 for every m.

In the corpus the theorem is transcribed and compared on
[[research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine/_index|L419's
stewart_two_base_engine lead]], which records the alignment, localization
and scale obligations that block a direct import into the coset-minimum
problem; the doubly logarithmic rate is what every citing page prices. No
claim consumes it.
