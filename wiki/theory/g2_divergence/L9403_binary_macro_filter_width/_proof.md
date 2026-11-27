---
name: theory/g2_divergence/L9403_binary_macro_filter_width/_proof
title: "Integer filters cannot narrow the full binary shadow below twice the threshold — proof"
desc: "For the 243/128 binary-tail shadow and its coset normalization, every integer filter preserving the rational power has torus width at least 2/243."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Integer filters cannot narrow the full binary shadow below twice the threshold — proof

***

Put $r=p/q$. For the chosen coefficients define

$$
H_{-1}=0,\qquad g_j=(1-a)H_{j-1}-c_j,\qquad
H_j=aH_{j-1}+c_j=H_{j-1}-g_j.
$$

Then $H_d=a^dP(r)$. The filtered $h$ has finite digit coefficients
$g_0/p,\ldots,g_d/p$, followed by
$(1-a)H_d/p,(1-a)aH_d/p,\ldots$.
Their sum is zero. Since $a>1/2$, binary tails
$(1-a)\sum_{j\ge0}a^j e_j$ fill $[0,1]$: the two affine
images $[0,a]$ and $[1-a,1]$ cover it. A fixed finite prefix
therefore contributes an interval of signed length $H_d/p$.

Suppose the error set fits in an arc of width $w<2/p<1/2$.
It contains zero and is invariant under negation by complementing
all digits. Its principal lifts must then lie in $[-w/2,w/2]$.
A singleton finite digit gives
$\|g_j/p\|\le w/2<1/p$.
Initially $g_0=-c_0$ is integral, so $p\mid g_0$.
If $p\mid H_{j-1}$, then $g_j$ is integral; the same argument gives
$p\mid g_j$ and hence $p\mid H_j$. Thus $H_d$ is a multiple of $p$.
If nonzero, its tail interval has nonzero integral length on the circle
and covers the whole circle. This contradiction forces $H_d=0$,
equivalently $P(r)=0$.

For completeness, the symmetry assertion follows by lifting the short
arc to an interval containing zero. All its points have principal
representatives, their negatives also lie in that interval, and its
diameter is at least twice the largest absolute representative.

## The coset-normalized shadow

Subtract the constant $17\sum c_j/115$, which cannot change width.
The finite digit coefficients of the filtered $E$ are $G_j/p$, where

$$
G_j=131c_j+H_{j-1}/p,
$$

and the tail has signed length $H_d/(115p)$. This follows by combining
$(g_j/p+62c_j)/115$ and using $p-q=115$.

If this set fits in an arc of width $w<2/p$, its all-zero and all-one
words differ by $62\sum c_j/115$ modulo one. Since
$1/115>2/p$, they must agree modulo one. The translated set therefore
contains zero and is symmetric, so again every singleton digit has
principal absolute value less than $1/p$.

At $j=0$, $G_0=131c_0$ is integral, forcing $p\mid c_0$.
If $H_{j-1}=pK$, the condition is
$131c_j+K\equiv0\pmod p$. Because $131q\equiv1\pmod p$,
this gives $c_j+qK\equiv0\pmod p$, hence $p\mid H_j$.
Finally $H_d=pk$. A nonzero $k$ gives a continuous tail interval
of length at least $1/115>2/p$, impossible in the proposed short arc.
Again $P(r)=0$.

The unfiltered $h$ fills the two intervals $[-1/p,0]$ and $[0,1/p]$,
so its width is exactly $2/p$. Taking $P=115$ for $E$ recovers $h$
modulo integers and attains the same width.

## Scope

All binary tails, including constant tails, enter this proof.
A useful filter proved only on a smaller infinite ordinary-source
language is outside the statement. An annihilating filter such as
$P(X)=243-128X$ removes the rational power itself and cannot supply
a nonzero coefficient for a small-interval exclusion.
