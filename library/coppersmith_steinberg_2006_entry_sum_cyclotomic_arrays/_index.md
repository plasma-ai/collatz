---
name: coppersmith_steinberg_2006_entry_sum_cyclotomic_arrays
title: "Coppersmith and Steinberger (2006): On the Entry Sum of Cyclotomic Arrays"
desc: |
  Proves that the entry sum of a nonnegative integer cyclotomic array is a
  nonnegative integer combination of its side lengths, recovering the
  Lam-Leung restriction on the weight of a vanishing sum of roots of unity
  with nonnegative coefficients. Characteristic-0 vanishing-sum context for
  the cycle closure congruence.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-18T02:43:17Z
updated: 2026-10-07T20:53:40Z
---

# Coppersmith and Steinberger (2006): On the Entry Sum of Cyclotomic Arrays

[[_index|..]]

[[coppersmith_steinberg_2006_entry_sum_cyclotomic_arrays/coppersmith_steinberg_2006_entry_sum_cyclotomic_arrays.pdf|coppersmith_steinberg_2006_entry_sum_cyclotomic_arrays.pdf]]: ...

***

Don Coppersmith and John Steinberger, "On the Entry Sum of Cyclotomic Arrays,"
*Integers: Electronic Journal of Combinatorial Number Theory* 6 (2006), #A26.
Zenodo deposit: https://doi.org/10.5281/zenodo.8275405 (the deposit lists the
second author as "Steinberg, John"; the article prints "John Steinberger").

**Local reading copy.** A Markdown reading copy sits beside the PDF. No notice
is printed in the file; the Zenodo record (https://zenodo.org/record/8275405,
read 2026-10-02) states the rights "Creative Commons Attribution 4.0
International" with open access, the Creative Commons Attribution 4.0 license.

## Research digest

For a nonnegative integer cyclotomic array, the total entry sum is a
nonnegative integer combination of the side lengths (Theorem 1).  Under the
standard square-free correspondence, fibers are regular prime polygons and the
theorem recovers the Lam–Leung restriction on the weight of a nonnegative
vanishing sum (Theorem 3: the coefficient sum of a vanishing sum of \(n\)th
roots of unity with nonnegative integer coefficients is a nonnegative integer
combination of the primes dividing \(n\)).  The paper also emphasizes that
nonnegative arrays of dimension three or more need not be positive sums of
fibers, and that minimal ones can have entries superpolynomially large compared
to the volume of the array (citing its reference [9]).

## Bears on

**Bears on.** Indirect. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/no_conjugation_wall/_index|no-conjugation wall]]
of the cycle program asks what closes m-term vanishing sums in (Z/Delta)^x at
unknown factorization, and records that the classical characteristic-0 closers,
Mann's theorem and Conway-Jones among them, each use Galois conjugation at a
load-bearing step; the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/_index|staircase-descent lead]]
names the Mann/Conway-Jones/Lam-Leung/Dvornicich-Zannier classification as
cyclotomic machinery at small length, against a staircase demand of length about
2·10^20. This paper proves the Lam-Leung weight restriction (Theorem 3) through
the entry-sum theorem for cyclotomic arrays (Theorem 1). It treats vanishing
sums of complex roots of unity with nonnegative coefficients, not sums of
{2,3}-units modulo Delta, and it says nothing about the cycle closure; it is
vanishing-sum context at one remove from those relations, not a consumed result.
