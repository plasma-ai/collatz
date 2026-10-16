---
name: norton_1994_frequencies_large_values_divisor_functions
title: "Norton (1994): On the frequencies of large values of divisor functions"
desc: |
  Norton (1994): upper and lower bounds for how many n <= x have a generalized
  divisor function d_z(n) above a large threshold; the ordinary-divisor upper
  tail of Theorem 1.11 is recorded. It is an input to McNew–Setty's count of
  primitive covering numbers, a weak two-step tie to the odd-frame covering
  lead on L527.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-05T07:47:17Z
updated: 2026-10-07T20:33:23Z
---

# Norton (1994): On the frequencies of large values of divisor functions

[[_index|..]]

[[norton_1994_frequencies_large_values_divisor_functions/norton_1994_frequencies_large_values_divisor_functions.pdf|norton_1994_frequencies_large_values_divisor_functions.pdf]]: ...

[[norton_1994_frequencies_large_values_divisor_functions/theorem_1_11|theorem_1_11]]: Bounds integers with many divisors using an explicit one-sided exponential estimate.

***

Karl K. Norton, *On the frequencies of large values of divisor functions*,
*Acta Arithmetica* **68** (1994), no. 3, 219–244,
[DOI 10.4064/aa-68-3-219-244](https://doi.org/10.4064/aa-68-3-219-244).
The [canonical published PDF](norton_1994_frequencies_large_values_divisor_functions.pdf)
was acquired from the
[journal archive](https://matwbn.icm.edu.pl/ksiazki/aa/aa68/aa6833.pdf). The
file's text layer carries no copyright or license line; the publisher's record
(https://www.impan.pl/get/doi/10.4064/aa-68-3-219-244, read 2026-10-02) offers
the PDF under the link "Pobierz zgodnie z CC-BY" ("Free download under CC-BY
license" on the English site), a Creative Commons Attribution license whose
version the record does not name; the site footer "Copyright © 2026 by IMPAN.
All rights reserved." speaks for the site, not the article.

The [[norton_1994_frequencies_large_values_divisor_functions/theorem_1_11|ordinary-divisor specialization of Theorem 1.11]]
is recorded as an exact external input. Its full proof is not yet compiled.
The source studies the generalized divisor function $d_z(n)$, with
$d_2(n)=\tau(n)$; it distinguishes strict and non-strict upper tail counts.

Read status: claims checked for Theorem 1.11 (printed p. 221) and the
definitions (1.1)--(1.4) and the $\log_k$ and $O$ conventions it uses
(pp. 219--220), read clause by clause on the page images; the proof was not
read.

The selected estimate is sufficient for
[[mcnew_2026_densities_covering_numbers_abundant_numbers/theorem_2_3|McNew–Setty's primitive-covering count]],
without relying on a broad two-sided asymptotic across all thresholds.
Other estimates and proofs in the paper remain to be compiled.

## Bears on

**Bears on.** A weak, two-step tie. Theorem 1.11's tail bound for integers
with many divisors is an input to
[[mcnew_2026_densities_covering_numbers_abundant_numbers/theorem_2_3|McNew–Setty's bound on primitive covering numbers]],
the integers $n$ whose distinct divisors greater than one serve as the moduli
of a covering system while no proper divisor of $n$ has that property.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|The odd-frame periodic relaxation lead on L527]]
reads the 2-adic aperiodicity forcing against a covering frame, an ambient
modulus in the covering-system sense, and carries a received relaxation at
odd frames; a count of the moduli that support covers could serve that
covering-frame side. This is context, not a consumed result: the lead uses
no count of covering numbers, its covering semantics are not held in the
corpus, and the source says nothing about covering systems, parity words or
Collatz orbits.
