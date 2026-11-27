---
name: theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition/_proof
title: "Complete source peaks have an exact native first-dip decomposition \u2014 proof"
desc: "A capped peak moment bounds every actual cut and decomposes into the lower cohort, pre-dip price and joint future excess."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Complete source peaks have an exact native first-dip decomposition — proof

***

Since \(M_H(n)\) is an integer in \([1,H]\),

\[
M_H(n)^{1/4}=1+\sum_{h=2}^H
\bigl(h^{1/4}-(h-1)^{1/4}\bigr)\mathbf1_{M_H(n)\ge h}.
\]

Summing over original sources gives the stated layer-cake identity.
Each source that reaches \(H\) contributes \(H^{1/4}\), proving the
climber lower contribution. At any cut, a live contribution is at a visited
value, a frozen contribution is \(H^{1/4}\), and a killed contribution is
zero. Each is bounded by the same source's full capped peak, proving the
cut upper bound without counting repeated visits or merged paths again.

Follow a source \(n\in[L,R)\) to its specified first boundary. Before an
upper hit or repeat there are only finitely many states in \([L,H)\), so
this stops in finite time. A first downward crossing is an even halving,
because the odd branch strictly increases on positive integers. Thus
\(L/2\le v_n<L\). If it dips, deterministic continuation gives
\(M_H(n)=\max(a_n,M_H(v_n))\). If it exits then both sides of the
nondip equality are \(H\); if it repeats, the whole cycle has already
been seen and \(M_H(n)=a_n\). Apply
\(\max(a,b)^{1/4}=a^{1/4}+(b^{1/4}-a^{1/4})_+\) and sum, including
the low original sources \(1\le n<L\). This proves \(C=C(L,H)+P+J\).

At \(H=R^3\), the assumed cofinal bound gives
\(N(R,R^3)=o(R^{21/32})\). The
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|fixed-root consumer]]
contradicts an unbounded ordinary orbit. It supplies no upper estimate for
\(C\), \(P\), or \(J\).

The inequalities and identities are compatible with bounded cycles. The
finite controls on the other maps evaluate their actual native source
populations. No finite growth trace is a claim of divergence.
