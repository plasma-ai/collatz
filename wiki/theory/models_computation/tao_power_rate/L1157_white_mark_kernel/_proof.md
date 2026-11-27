---
name: theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_proof
title: "Proof of L1157"
desc: "The weighted white-point expectation has an exact conductor-lowering recurrence; a fixed-length block has norm tending to one."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Proof of L1157

***

All definitions are those of
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|L1157]].
This is an author-recorded proof.

## Keeping the actual probability law

The paired character estimate in
[[theory/models_computation/tao_power_rate/notation|the shared notation]]
gives $|\Phi_n(\xi,\tau)|\leq\mathbb E e^{-\epsilon^3W_n}$.
Put $s=\epsilon^3/\log2\in(0,1)$.
Concavity gives

$$\mathbb E e^{-\epsilon^3W_n}
=\mathbb E[(2^{-W_n})^s]\leq G_n(\xi)^s.$$

This is uniform in the size twist $\tau$ because conditioning on the
pair sums has already removed that twist from the absolute-value bound.

Condition on the first Pascal variable $b$.
Deleting its column and subtracting $b$ from subsequent heights changes
the phase at $(j,y)$ to that at $(j-1,y-b)$ of level $N-2$ and frequency
$\xi2^{-b}$. The removed column is marked only if $b=3$, when its phase
is $\xi/4$ modulo $3^N$. The remaining pairs are independent with their
original law. This proves $G_N=K_NG_{N-2}$, also for odd $N$.
Equivalently,

$$K_Nf=\mathbb E_b f(\xi2^{-b})
-\frac18\mathbf1_{\{\text{white at }(1,3)\}}f(\xi/8).$$

No cancellation or enlarged collection of triangle arrangements enters
this positive recurrence.

## Why fixed blocks do not contract

For fixed $k$ and large $n$ put

$$L=\lfloor\log_2(\epsilon3^{n-2k})\rfloor,\qquad \xi=2^L.$$

On $B_k\leq L+1$, every phase in the first $k$ columns has ordinary
nonnegative-power numerator $2^{L+1-B_j}$. Since $B_j\geq2j$,
its size is at most $2^L\leq\epsilon3^{n-2k}$, hence it is black at
its conductor $n-2j+2$. Every marked point is black on this event.
The positive block operator applied to one is therefore at least
$\Pr(B_k\leq L+1)$.

Its norm is at most one because each factor is substochastic.
The exact negative-binomial tail is

$$\Pr(B_k>L+1)=2^{-(L+1)}
  \sum_{h=0}^{2k-1}\binom{L+1}{h}
=O_{k,\epsilon}(n^{2k-1}3^{-n}).$$

This tends to zero, proving the asserted norm limit. The same frequency
need not retain this property throughout a number of columns proportional
to $n$. The proof gives no obstruction to a complete-product exponential
estimate.

## An integer dynamic program and rigorous tail

Let $J=\lfloor n/2\rfloor$, choose an integer cutoff $H\geq2J$, and let
$I_j(y)/2^{y+j}$ be the total weighted mass at height $y\leq H$ after
$j$ columns. Start with $I_0(0)=1$ and other entries zero.
Write $I_j(y)=0$ for negative indices. The exact recursion is

$$I_j(y)=2\sum_{b\geq2}(b-1)I_{j-1}(y-b)
-2\mathbf1_{\{\text{white at }(j,y)\}}I_{j-1}(y-3). \tag{1}$$

Indeed the factor after using the common denominator is $2(b-1)$.
Only $b=3$ gets the extra factor $1/2$, removing $2I_{j-1}(y-3)$
at a white point. Two successive prefix sums evaluate the convolution
in $O(H)$ integer operations per column.

All increments are positive, so truncation discards exactly the paths
with $B_J>H$. Put

$$A=\sum_{y\leq H}I_J(y)2^{H-y},\qquad
T=\sum_{h=0}^{2J-1}\binom Hh.$$

The unweighted omitted probability is $T/2^H$: $B_J$ is the time of
the $2J$-th success in independent fair Bernoulli trials.
Since every weight is in $[0,1]$,

$$\frac{A}{2^{H+J}}\leq G_n(\xi)
\leq\frac{A+2^JT}{2^{H+J}}. \tag{2}$$

The retained implementation uses only integer modular decisions and integer
arithmetic in (1)-(2). Its separate word enumeration checks the full
retained numerator, including odd levels and varying frequencies.
These finite checks do not prove a maximum-frequency or asymptotic estimate.

## Controls

Negating $\xi$ preserves $W_n$ and $G_n$, consistent with 3x-1.
The implication from (H) to density uses additional downward size drift,
which the 5x+1 control lacks. The kernel concerns integer residue states
and a probability law on possible words, not one positive orbit.
