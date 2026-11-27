---
name: theory/models_computation/growing_burst_arithmetic/L8184_native_pointwise_volume_bound/_refutation
title: "Argument for L8184"
desc: "Exact counterexample to the statement and its scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# Argument for L8184

***

This statement is false already for the actual original n_0=27, T=12,
m=6 and t=2. Here n=9 and the next kernel has degree bound eight and
dimension six. Its complete native word, an integer basis of the next
kernel, the nonzero good final minor, and the exact ratio are retained in
`assets/good_volume.json` in the shared evidence.

If B is any full-rank row basis of this kernel and MB multiplies each
row polynomial by 243z-128, the squared ratio is

\[
\frac{\gamma^2}{243^{12}}=
\frac{\det((MB)(MB)^T)}{243^{12}\det(BB^T)}
=\frac{
5627456073599253494424659421244357150909991466181220670433644109909547825
}{
5781620507612903120500124136047643632665348129695944404725961560113619249
}<1.
\]

The checker replays every conductor from 27, verifies the kernel equations
and full rank of the retained rows, recomputes both Gram determinants and
checks the nonzero order-six minor. The ratio is independent of the
chosen basis or a finite-index replacement, because both Gram determinants
gain the same squared change-of-basis factor.

A separate guarded balanced witness uses the word `010101010010`, the
positive original 331224798850066383865363111, and all 24 noncontracting
complete bursts. Its four-dimensional next kernel has squared ratio
219320811022062405321967/227384817080741739365103<1. That witness's final
order-six minor is zero, so only the 27 witness refutes the additional
good-order assertion. The shared `assets/native_volume.json` retains its
full data and index reversal.

Neither finite witness is a divergent trajectory. They do not refute a
source-conditioned cofinal bound or cumulative native volume amortization.
The safe singular-value lower bound (P-Q)^d remains valid.
