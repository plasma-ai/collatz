---
name: theory/models_computation/growing_burst_arithmetic/L8185_positive_chain_volume_amortization/_refutation
title: "Argument for L8185"
desc: "Exact counterexample to the statement and its scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# Argument for L8185

***

This statement is false. Set m=8, M=1000, L=2m-1 and

\[
v_j=100mM^L+\sum_{r=1}^{m}(-M-r)^jM^{L-j},\qquad 0\le j<2m.
\]

These are positive integers. For odd j, the magnitude of the sum is at
most m M^L(1+m/M)^j<10M^L, whereas the positive offset is 800M^L;
for even j every summand is positive. The exact order-eight minor is
nonzero. The evidence recomputes it, constructs every integer kernel in
the full finite chain, and computes the product

\[
\prod_{t=0}^{m-2}
\frac{\det((\mathcal M B_t)(\mathcal M B_t)^T)}{P^{2d_t}\det(B_tB_t^T)}<1,
\quad d_t=\operatorname{rank}K_{t+1},\quad \mathcal M r=(Pz-Q)r.
\]

The last zero-dimensional factor is one. The exact rational product and
the formula parameters are retained in `assets/positive_volume.json` in
the shared evidence, and are checked by recomputation, not accepted from
a cached success. Its logarithmic square-root ratio is approximately
-0.2131914593 bits; the proof of the strict inequality uses rational
arithmetic only.

These positive data have not been identified with native conductors.
This witness alone does not settle the native cumulative assertion.
The separate [[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|L8186]]
refutes that assertion with all native conductors retained. Source-dependent
relative-height repairs remain open; neither counterexample refutes L529.
