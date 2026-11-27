---
name: theory/g0_cycles/L1119_nonseparation_run_obstruction/_proof
desc: "The literal word and exact all-pairs comparison certify eight odd runs without any separating phase pair."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1119_nonseparation_run_obstruction/_proof

***

Read the word in the statement from left to right as successive shortcut
parities, indexed from zero. For its ordered one positions p_j compute

\[
\rho(w)=\sum_{j=0}^{16}3^{16-j}2^{p_j},\qquad
2\rho_{i+1}=3^{w_i}\rho_i+Dw_i.
\]

The exact values are N=27, K=17, D=5077565,
rho_0=206835955 and gcd(D,rho_0)=5. Thus q=1015513>1.
Every rotated word differs from the original, and there are eight
cyclic transitions from 0 to 1. These finite statements and all
following comparisons are recomputed from the retained word by the
evidence entry point.

For each unordered pair i<j, compare the two cyclic words until their
first differing bit, obtaining ell_ij<27. Compute the exact integer
abs(rho_i-rho_j)/2^ell_ij and compare it with D. All 351 comparisons
are strict in the nonseparating direction. The minimum normalized value
is 1021973/1015513. At the specified pair,

\[
\rho_5=533867315,\quad \ell_{0,5}=6,\qquad
\frac{533867315-206835955}{64\cdot5077565}
=\frac{1021973}{1015513}>1.
\]

This is a counterexample to the at-most-two-runs supplier. Its reduced
denominator exceeds one, so it is fully compatible with cycle exclusion.
The checker uses explicit failures, including under Python optimization;
it neither relies on a cached minimum nor repeats a random search.
