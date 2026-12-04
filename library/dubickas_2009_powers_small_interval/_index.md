---
name: dubickas_2009_powers_small_interval
title: "Dubickas (2009): rational powers in a small interval"
desc: A torus-interval exclusion theorem for rational powers, supplying an exact width threshold to compare with sparse rational-base return paths.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-10-26T11:03:57Z
updated: 2026-10-28T21:04:29Z
---

# Dubickas (2009): rational powers in a small interval

[[_index|..]]

[[dubickas_2009_powers_small_interval/dubickas_2009_powers_small_interval.pdf|dubickas_2009_powers_small_interval.pdf]]: ...

***

Artūras Dubickas, *Powers of a rational number modulo 1 cannot lie in a
small interval*, *Acta Arithmetica* 137 (2009), no. 3, pp. 233–239,
[DOI: 10.4064/aa137-3-4](https://doi.org/10.4064/aa137-3-4).
The cited edition is the seven-page journal PDF served by
[the publisher](https://www.impan.pl/shop/publication/transaction/download/product/82938).

**Terms.** The
[publisher's article page](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/137/3/82938/powers-of-a-rational-number-modulo-1-cannot-lie-in-a-small-interval),
inspected on 26 October 2026, labels the download CC-BY without specifying
a version. The first printed page carries Instytut Matematyczny PAN
copyright 2009. The card records the publisher's unversioned CC-BY grant.

**Read status.** Bibliographic data, the introduction and the statement of
Theorem 1 are read. For coprime integers $1<q<p<q^2$, that theorem excludes
eventual confinement of $\{\xi(p/q)^n\}$, with real $\xi\ne0$, in any closed
torus interval of length $1/p$. Its proof has not been verified here.

**Prospective use.** The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired-return recurrence]]
leads to a rational-power confinement question. Applying this theorem
requires the actual interval width and placement to be established; a
confinement statement in a wider interval does not meet its hypothesis.
No Collatz exclusion is asserted.

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|paired-path source comparison]]
checks Theorem 1 on the page 234 image, with Theorem 3 in the text.
For p=243, q=128 its arithmetic hypotheses hold,
but the actual nearest-integer shadow occupies a torus arc of width
2/243, twice the theorem's 1/243 threshold. A shifted one-sided
shadow has width 1/115, also too large. No source proof is audited
by that applicability check.

The [[../wiki/research/g2_native_remainder/transported_defects/arithmetic|correlated-cell comparison]]
retains the source-prefix residue and real-tail interval together. Its
uniform dyadic scaling obstruction explains why that repair does not meet
the stated small-interval hypothesis; it proves no binary-source exclusion.

The
[[../wiki/research/models_computation/native_quotient/_integer_survivors|signed native-survivor analysis]]
uses the same width comparison only to diagnose a proposed transfer. Its
integer repetition theorem is re-derived directly; this interval theorem
is not used as a positive-survivor exclusion premise.
