---
name: theory/g2_divergence/native_remainder/L9166_recoding_consecutive_windows/_proof
title: Proof of L9166
desc: Two zeros per aligned block bound every shifted count prefix; positive-three height contraction and a gain threshold pay every restart.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# Proof of L9166

Use the exact ordinary recoding of
[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|L9158]].
Its four transition words are
$$
00:0111110,\quad01:0111011,\quad
10:1110110,\quad11:1110011.
$$
They each have five ones, and their allowed joins have no one-run
longer than five. L9158 supplies integrality, the literal affine update,
and $2\le W_0<r$.

At any literal anchor, a prefix of length $7k$ consists of $k$ aligned
blocks with an initial partial block removed and a terminal partial block
of the same length added. Each full block has two zeros, so those partial
counts differ by at most two. Thus
$$
|5k-O_W(a,a+7k)|\le2.
$$
This gives both count inequalities of
[[theory/g2_divergence/native_remainder/L9154_finite_return_consumer/_index|L9154]]
with the same $b=c=2$ at every anchor.

For $N=7k+h$, $0\le h<7$, one has $O_W(a,a+N)\ge5k-2$ and hence
$$
\frac{3^{O_W(a,a+N)}}{2^N}
\ge\frac{(243/128)^k}{576}.
$$
The exact inequality $243^{11}>1152\cdot128^{11}$ pays a gain of
at least two for every $N\ge77$.

For every ordinary state $y\ge2$, $S(y)\le3y/2$. Therefore
$$
\frac{W(a+N)^3}{4^N}\le V^3\left(\frac{27}{32}\right)^N.
$$
Since $27/32<1$, the displayed integer $T$ in the statement exists;
height is paid for every $N\ge T$. The first odd endpoint after
$\max(77,T)$ is at most five steps later, by the one-run bound.
All window conditions now hold.

Repeat at that very endpoint. The height waiting time is recomputed
from its actual value, while the count constants stay $b=c=2$.
This gives a consecutive infinite chain on the single original output.
The L9154 conclusion yields divergence and cofinal bounded-depth pd times.

## Scope and controls

This constructs the requested type of windows for the already-known
different output $W$. It contradicts a globally least H2 original that
is binary from time zero, but neither proves standalone binary exclusion
nor extracts such a tail from arbitrary H2. It gives no upper estimate
for the designated remainder $R$.

The future-height factor for native five would be $125/32>1$, so the
height waiting proof fails there. For signed three, product gain need
not imply positive value gain; the L9154 consumer's positive forcing
is essential. A rational orbit does not receive the claimed ordinary
initial price or an integer minimality contradiction.
