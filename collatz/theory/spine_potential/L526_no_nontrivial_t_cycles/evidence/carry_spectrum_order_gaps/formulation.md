---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/formulation
title: Probed formulation
desc: |
  The probed formulation, verbatim: exhaustive spectrum census with
  L371(ii) controls, 24-rung ladder prefixes, one-sided gaps at literal
  targets, K <= 20 rigidity deepening, and the bounded valuation-decoder
  target scans at upper-convergent cells.
tags: []
sources: []
created: 2026-07-31T16:10:51Z
updated: 2026-07-31T16:10:51Z
---

# Probed formulation

***

For each toy cell, enumerate and sort the entire carry spectrum.
Verify exactly that the only values at most 3^K are 3^K - 2^K and
3^K - 2^(K-1), that 3^K is absent, and that the first value above it
is 3^K + 2^(K-2). Record the first 24 values above 3^K, then insert
every relevant actual full-modulus target x*|Delta| near 3^K into the
sorted spectrum and measure its two one-sided gaps. As a test of
cell-address sensitivity, compare the 24-rung prefix at (K,A) = (4,9)
and (4,11). Deepening: for every 3 <= K <= 20 at A = K+5, the first
seven offsets above 3^K divided by 2^(K-3); and at upper-convergent
cells (5,8), (41,65), (306,485), the exact target test
x*Delta in C(A,K) via the valuation decoder, bounded x <= 64, 256,
2048. This tests an empirical exact ladder and the near-target gap
interface, not a closed-form Ostrowski theorem.
