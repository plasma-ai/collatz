---
name: theory/models_computation/moving_scale_hubs/L5409_minimum_weight_contraction_barrier/_proof
title: "A minimum power weight does not give all-scale contraction: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A minimum power weight does not give all-scale contraction: argument

***

The exact finite graph at \(A=183\), with all exits or internal
cycles resolved, gives

\[
F_q(183)=q^4(256+80q+68q^2+18q^3),
\]
\[
O_q(183)=q^4(1225+16q+33q^2+5q^3).
\]

These coefficient identities are recomputed in the evidence. For
\(1\le q\le5/4\),

\[
\frac{2O_q-5F_q}{q^4}
=1170-368q-274q^2-80q^3\ge1005/8>0.
\]

Also \(5^{32}>2^{73}\), hence \(5/2>2^{41/32}\).
For the lower baseline, consider odd multiples of three in
\([(2A-1)/3,A)\). Their distinct upper exits have singleton fibres:
their only ancestors are doublings, already outside the interval.
There are \(A/18+O(1)\) such roots, all comparable to \(A\). Their
weights are bounded below by a positive constant times
\(A^{\log_2 q}\), proving the baseline.

Therefore an energy exponent below \(41/32\) requires
\(\log_2 q<9/32\). Since \(2^{9/32}<5/4\), the finite obstruction
covers the entire useful power range for an all-scale pure contraction.
It does not address the source and cross terms of a full recurrence.
