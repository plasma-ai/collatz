---
name: theory/g2_divergence/L4504_minimal_slope_adaptive_filter_barrier/_proof
title: "Stabilization of minimal-slope moving filters \u2014 argument"
desc: "Exact argument and scope of L4504."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Stabilization of minimal-slope moving filters — argument

***

For a recurrence $qz_{t+1}=pz_t+c_t$ with $p=243,q=128$ and bounded
positive carries, let
$b_t=-\sum_{j\ge0}c_{t+j}q^j/p^{j+1}$. Then
$z_t=C r^t+b_t$, with $C=z_0-b_0>0$ for a positive source.
For paired inputs $c_t\in\{251,287\}$, giving
$-287/115\le b_t\le-251/115$. For all length-seven, weight-five
words, $211\le c_t\le844$, giving the corresponding output bound
$-844/115\le b'_t\le-211/115$.

Let $h_D$ be the sum of the positive coefficients of $\gamma_D$.
Since their sum is zero, $h_D\le135(D+1)$ and

\[
\gamma_D(S)x_t=C_x\frac{115}{128^D}r^t+B_{D,t},\qquad
|B_{D,t}|\le\frac{36h_D}{115}\le\frac{4860(D+1)}{115}.
\]

Compare with $y_t=C_y r^t+b'_t$ and divide by $r^t$. The error
assumptions imply $C_y-C_x115/128^{D(t)}\to0$. An unbounded
subsequence of $D(t)$ would force $C_y=0$, impossible for a positive
output source. Thus $D(t)$ is bounded; its distinct, finitely many
multipliers force it to be eventually constant. The error is then bounded.

Fix that degree. On a long enough zero-digit window its filtered carry
vanishes because $\gamma_D(1)=0$. Every legal output block then forces

\[
128E_{t+1}=243E_t-c_t,\qquad211\le c_t\le844.
\]

The word is determined by $-E_t\bmod128$, and the offset successor is
$-T^7(-E_t)$ if that word has weight five. Any cycle of this integer
offset graph is bounded; its reverse real sum puts every cycle state
in $[211/115,844/115]$, hence in $\{2,3,4,5,6,7\}$. The exact table is

| offset | actual word | weight | legal successor |
| --- | --- | --- | --- |
| 2 | 0111111 | 6 | none |
| 3 | 1001111 | 5 | 1 |
| 4 | 0011111 | 5 | 1 |
| 5 | 1101101 | 5 | 7 |
| 6 | 0100111 | 4 | none |
| 7 | 1011011 | 5 | 10 |

There is no cycle in this set. Within any finite error interval, a
sufficiently long zero window therefore kills every possible offset.
Arbitrarily long input zero runs contradict the eventual fixed degree
and bounded error. This uses exact arithmetic of one proposed integer
output; it is not a symbolic proof excluding all paired positive inputs.

The result does not cover positive limiting filter slopes, output blocks
with another growth rate, or errors and degrees comparable to $r^t$.
The constants and the offset table are specific to the ternary positive
map. No corresponding contraction for the signed or quinary controls is
asserted; those require different carries and leading components.
