---
name: theory/g2_divergence/L4931_original_completion_divergence_equivalence/_proof
title: "Proof of L4931"
desc: "The finite nonrepeating reciprocal bound identifies bounded source completion with divergence; under divergent input this makes a cofinal relative-carry bound an equivalent divergence instrument."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# Proof of L4931

***

## Completion on one positive ordinary trajectory

In $z=x+1$ coordinates, a native odd step multiplies by $3/2$ and
a native even step sends $Y$ to $(Y+1)/2$. If $Q$ is the accumulated
homogeneous gain, then the completion $Y/Q$ is unchanged at an odd
step and is multiplied by $1+1/Y$ at an even step. It is positive
and nondecreasing.

If no positive trajectory state repeats, all finite prefixes are
pairwise distinct. Apply
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
to each finite prefix with $M=1$. Its uniform bound gives, by increasing
finite partial sums,

$$
\sum_{s\ge0}\frac1{x_s}\le
\frac8{1-2^{-1/40}}<\infty.
$$

Consequently the sum of the even-step $1/Y_s$ is finite.
Since $\log(1+u)\le u$ for $u\ge0$, the completion product is bounded.

Conversely a positive integer orbit that does not tend to infinity visits
some finite set infinitely often, so a state repeats and the orbit becomes
periodic. Every positive cycle contains an even native step: an all-odd
cycle would multiply its positive $z$ coordinate by a power of $3/2$
greater than one. The cycle's affine $z$ map is $Y\mapsto gY+B$, with
$B>0$ from the even letter. At a positive fixed value,

$$
g=1-B/Y<1.
$$

Completion is multiplied by $g^{-1}>1$ on every circuit and is unbounded.
A nonrepeating positive integer orbit visits each finite set only finitely
often, so it tends to infinity. This proves all three equivalences.

## The exact coupled criterion

For a second positive input trajectory and an exact transported affine
comparison, let $P,Q$ be the actual gains from the fixed original cuts.
The slope is $a=a_0Q/P$, even when input and source clocks differ.
At each actual comparison,

$$
1+\rho=\frac{Y/Q}{a_0X/P}. \tag{1}
$$

If the input diverges, the first part gives a finite upper bound for
$X/P$ and positivity and monotonicity give a positive lower bound.
Equation (1) therefore makes an upper bound for $\rho$ equivalent to
an upper bound for $Y/Q$. Cofinal bounds suffice because source
completion is nondecreasing. The first part then identifies this with
divergence of that same ordinary source.

For unit-gap input returns of depths at least two, the elementary bound
$X_0\le X/P<X_0+4$ also suffices; no reciprocal theorem for the source
has to be assumed when proving a carry estimate.

## Meaning, integrality, and controls

L6000 retains the terminal correction for finite nonrepeating segments.
Its argument counts parity residues of actual integers and injects
distinct input states into distinct endpoints. This cannot be applied
to a repeatedly traversed cycle, an infinite family of words, or a
sequence of changing positive lifts.

The positive ternary compression uses an odd-frequency threshold strictly
between $1/2$ and $\log_3 2$. There is no such threshold for multiplier
five. The signed native coordinate does not have the same positive
deposits or the positive-cycle inequality above. Thus no excluded control
cycle is ruled out by this theorem.

An equivalent formulation may still be an effective instrument.
The theorem does not make a carry proof impossible, nor rule out a
cheaper common-future construction. It identifies the quantitative input
that such a proof must supply. Divergence alone does not give H2;
cofinally bounded complete future depth remains a separate condition
in the original-minimum descent.
