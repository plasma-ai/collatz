---
name: massey_1969_shift_register_synthesis
title: "Massey (1969): Shift-register synthesis and BCH decoding"
desc: |
  Minimal linear feedback registers over an arbitrary field. A failed
  next prediction determines the new minimum length, but neither
  forces future discrepancies nor bounds integral coefficient heights.
tags: []
sources: []
license: reserved
created: 2026-10-20T19:56:00Z
updated: 2026-10-29T07:59:55Z
---

# Massey (1969): Shift-register synthesis and BCH decoding

[[_index|..]]

***

## Source

James L. Massey, *Shift-Register Synthesis and BCH Decoding*, IEEE
Transactions on Information Theory **IT-15** (1), 122–127 (January 1969),
[doi:10.1109/TIT.1969.1054260](https://doi.org/10.1109/TIT.1969.1054260).
The selected edition is the six-page journal scan from the
[ETH author archive](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI411.pdf),
linked by its
[author bibliography](https://www.isiweb.ee.ethz.ch/archive/massey_pub/dir/pdf.html).

The publisher-deposited DOI record points to
[IEEE copyright terms](https://ieeexplore.ieee.org/Xplorehelp/downloads/license-information/IEEE.html),
read on 2026-10-20. No open license is stated; the term is `reserved`.
No file of this source is held: no license on record permits its
redistribution.

## Digest and reading status

**Read status: claims checked, proofs unverified.** The definitions,
Theorems 1–3 and adjoining algorithm notation on printed pages 122–125
were inspected. The algorithm's correctness and later BCH applications
were not verified.

Over any field, a length-`L` register requires
`s_j+sum_(i=1)^L c_i*s_(j-i)=0` for `L<=j<N` on a prefix of
length `N`. The final coefficient may vanish, so register length need
not equal connection-polynomial degree. Let `L_N` be the least length.
Theorem 2 (page 124) says a successful prediction by a minimal register
leaves `L_N` unchanged; a failed prediction gives

\[
 L_{N+1}=\max(L_N,N+1-L_N).
\]

Theorem 1 gives the corresponding lower bound for a failed register
not assumed minimal. Theorem 3 describes all minimum registers using
the terminal algorithm data, with uniqueness when `2L_N<=N`.

## Use

The [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
selection program]] needs actual eligible rank jumps and small integral
selectors. This source controls a jump **conditional on a discrepancy**.
It proves neither that discrepancies occur infinitely often in a given
source nor that field recurrences lift to integral vectors of affordable
height. Those are separate mathematical inputs.

[[../wiki/theory/models_computation/L11233_finite_native_ge_root_credit/_index|L11233's finite-source binary-GE argument]]
rederives the needed Theorem 1 jump inequality within its own proof.
It uses that inequality to exclude a specified interval of recurrence
orders and then bounds an endpoint representation. It does not use
the synthesis algorithm or claim an integral height bound from this source.
