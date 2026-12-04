---
name: theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_proof
title: "Finite construction of every anchor envelope \u2014 proof"
desc: "Every exact occupied source cell through depth D queries the actual anchor profile only through max(H(z),17D), without a convergence assumption."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# Finite construction of every anchor envelope — proof

Let an occupied forward cell at time \(t\) have affine data
\(2^A n_t=Pm+C\), \(P=3^t\), \(C\ge0\), and least occupied source
\(l\). Because this is the actual positive odd orbit of \(l\),
\[
P+C/l=\prod_{i<t}(3+1/n_i(l))\le4^t,\qquad A\ge t.
\]
The L5730 envelope query therefore satisfies
\[
d_{\max}=\lfloor\log_2((P+C/l)^{16})\rfloor-15A+1
\le17t+1\le17D+1.
\]
An incoming option has \(1\le h\le11\). If \(d\ge h\), its only
outgoing query is \(F_z(d-h)\), at a budget at most \(17D\); for
\(d<h\) it uses only the finite incoming suffix. Computing \(\lambda\)
itself needs budget \(H(z)\), proving the stated value of \(Q\).

Accumulate the actual positive valuations and record maxima until their sum
reaches or exceeds \(Q\). There are at most \(Q+1\) steps. An optional
stop at the literal state 1 is exact: every subsequent valuation is 2 and
every subsequent weight increment is -1. No assumption of eventual
convergence is made. Every query beyond the constructed budget must fail,
rather than returning an uncertified extension.

This bounds construction, not the truth of universal rejection. There are
still unbounded anchors and actual profiles. At \(z=2^{3000}-1\), the
first 2000 steps cannot reach 1, but the finite constructor gives
\((H,\lambda,D,Q)=(47999,26991,9029,153493)\) for \(G=99\).

**Integrality and controls.** Occupancy makes the product the trajectory of
one unchanged positive integer. The safe factor 4 uses the literal map and
fails for \(5n+1\). The finite-profile method alone excludes no cycles;
terminal padding by twos applies only to literal \(3n+1\). Native cycle
failures remain occupied in the retained shell checks.
