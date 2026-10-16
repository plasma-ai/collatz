---
name: saye_2022_two_conjectures_concerning_ternary_digits_powers
title: "Saye (2022): On two conjectures concerning the ternary digits of powers of two"
desc: |
  A computer search over the trailing ternary digits of 2^n finds no
  counterexample with n <= 2·3^45 to Erdős's conjecture (no digit 2 only for
  n = 0, 2, 8) or Sloane's (no digit 0 only for n = 0 to 4 and 15). A
  published finite check beside the corpus's own ternary-digit calibration
  table and Lagarias's 3-adic omission bounds; it proves neither conjecture.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:39:21Z
---

# Saye (2022): On two conjectures concerning the ternary digits of powers of two

[[_index|..]]

[[saye_2022_two_conjectures_concerning_ternary_digits_powers/lemma_1|lemma_1]]: States that u_k = 2·3^(k-1) is the least positive u with 2^u congruent to 1
modulo 3^k, that exponents whose powers of two agree modulo 3^k differ by a
multiple of u_k, and that adding i·u_k to an exponent j shifts the (k+1)st
ternary digit of 2^j by i times its last digit, modulo 3.

[[saye_2022_two_conjectures_concerning_ternary_digits_powers/main_theorem|main_theorem]]: Reports a computer search showing that for every n at most 2 times 3^45,
about 5.9 times 10^21, the ternary expansion of 2^n contains a 2 unless n is
0, 2 or 8, and contains a 0 unless n is 0, 1, 2, 3, 4 or 15.

***

Saye, Robert I., On two conjectures concerning the ternary digits of powers of
two. J. Integer Seq. 25 (2022), Art. 22.3.4, 9 pp.

Saye tests by computer two conjectures on the ternary digits of powers of two:
Erdős's, that only 2^0, 2^2 and 2^8 have no digit 2, and Sloane's, that every
power of two other than 2^0, 2^1, 2^2, 2^3, 2^4 and 2^15 has a digit 0 (p. 1).
The main result (unnumbered, p. 5) is that no counterexample to either exists
with exponent n <= 2·3^45, about 5.9 × 10^21, extending the earlier range
n <= 2·3^20 that the paper attributes to Vardi; the paper restates this as
2^n containing every ternary digit for 16 <= n <= 2·3^45 (p. 2). The search
rests on Lemma 1 (p. 3): u_k = 2·3^(k-1) is the order of 2 modulo 3^k, and
adding 0, u_k or 2u_k to an exponent keeps the last k ternary digits of the
power while running its (k+1)st digit through all three values, so the
exponents whose trailing digits avoid a given digit can be generated in
increasing order (Algorithm 1, p. 4). The paper also computes and plots the
least n for which the last k digits of 2^n avoid a given digit (pp. 5-7),
entered in the OEIS as A351927 and A351928 (p. 8). Nothing in the paper is a
proof of either conjecture.

**Read status.** Claims checked: the main result and Lemma 1 were read clause
by clause on the print. The proof of Lemma 1 (pp. 7-8) was read but not
checked step by step; the computation has not been rerun.

Source: <https://cs.uwaterloo.ca/journals/JIS/VOL25/Saye/saye3.html>. Neither the file nor its article page
(https://cs.uwaterloo.ca/journals/JIS/VOL25/Saye/saye3.html, read 2026-10-02)
prints a notice; the journal's Copyright Statement
(https://cs.uwaterloo.ca/journals/JIS/, read 2026-10-02) says "Authors retain
the copyright of their submitted papers." and that "authors grant the Journal a
perpetual, royalty-free license to publish this paper in any collection of
Journal papers in any form", granting readers no reuse, every other right
reserved.

**Results.** [[saye_2022_two_conjectures_concerning_ternary_digits_powers/main_theorem|Main result]] (p. 5, unnumbered; also pp. 1,
2, 8); [[saye_2022_two_conjectures_concerning_ternary_digits_powers/lemma_1|Lemma 1]] (p. 3, proved pp. 7-8).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The
[[../wiki/theory/g2_divergence/_index|divergence area chapter]] banks a
certified table of the ternary digits of 2^n for n <= 10^4, whose digit-2-free
exponents are exactly 2 and 8, as a calibration asset beside the published
trailing-digit verifications, and
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/_index|the erdos_ternary_pretest lead]]
makes that table the finite calibration of its pre-test for never-dip
instruments, which must settle Erdős's conjecture for every n > 10^4 or name
the +1-dependent mechanism they need that the conjecture lacks. The
[[saye_2022_two_conjectures_concerning_ternary_digits_powers/main_theorem|main result]]
is such a published verification and reaches n <= 2·3^45, far past the table,
but it is a computation the corpus has not rerun and a finite check: it does
not settle the tail the pre-test asks for, and no lead consumes it. The card is
a companion to
[[lagarias_2009_ternary_expansions_powers_2/_index|Lagarias (2009)]], which
bounds how often doubling a nonzero 3-adic integer omits the digit 2; Saye
tests the actual powers of two, Lagarias counts for every nonzero 3-adic
start.
