---
name: theory/g1_tower/L8883_h1_source_ratio_exclusion/_proof
title: "Proof: H1 excludes bounded complete-source ratios"
desc: "An explicit complete-source ratio corollary of the ordinary linear-envelope exclusion, with the original integer bank reconstructed and shallow runs retained."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: H1 excludes bounded complete-source ratios

***

The input is
[[theory/g1_tower/L3500_h1_linear_anchor_envelope/_index|the ordinary
linear-envelope exclusion L3500]]. It states that an integer H1 orbit
cannot have $y_j=O(j)$ at its odd-run starts, in the notation below;
adding one to the value does not change this bound. Its full counting proof is
retained there: future pd witnesses have logarithmic capacities under a
linear envelope, while distinct ordinary integers of depth at least $D$
have total capacity tending to zero relative to the covered interval as
$D$ grows. No density assumption or reciprocal summability is used.

## Full source and the integer bank

Put $q=2/3$ and

$$F_J=1+\sum_{i=1}^J C_i(1-2^{-g_{i-1}}).$$

For a run starting at $y_j$, $d_j=v_2(y_j+1)$ odd steps give
$3^{d_j}(y_j+1)/2^{d_j}-1$, and the following $g_j$ even steps divide
this number by $2^{g_j}$. Telescoping yields, for the same $x_0=y_0$,

$$C_J(y_J+1)=x_0+F_J. \tag{1}$$

If $R_J$ were bounded, then

$$y_J+1\le(x_0+1)\frac{1+\sum_{i=1}^J C_i}{C_J}=O(J),$$

contradicting L3500. If $0<a\le C_J\le b$, boundedness of
$R_J$ follows immediately.

Conversely, take a complete formal word and suppose its dyadic source is
$-x_0$ for a positive ordinary integer $x_0$. Define $y_J$ by (1).
The denominator of $F_J$ divides $3^{S_J}$, so that of $y_J+1$ divides
$2^{S_J+G_J}$. The dyadic tail identity

$$y_J+1=-\frac{1}{C_J}\sum_{i>J}
 2^{G_{i-1}}(2^{g_{i-1}}-1)q^{S_i} \tag{2}$$

shows it is also in $\mathbb Z_2$, hence is an ordinary integer. The
first summand in (2) has valuation $d_J$ and all later ones have larger
valuation, giving $v_2(y_J+1)=d_J\ge1$. Positivity of the rational
right side of (1) then makes $y_J\ge1$. The telescoping recurrence
reconstructs exactly the prescribed odd run and even gap: after the
odd steps its even value is $2^{g_J}y_{J+1}$, with $y_{J+1}$ odd.
Thus the word is realized by the original positive integer $x_0$.

A periodic positive orbit cannot have H1: its depth stream is bounded,
and a discounted maximum beyond any starting time gives a future pd time.
So this realization has no repeated value and is divergent (a bounded
subsequence of a deterministic integer orbit would force a repeat).
The bounded-$R_J$ contradiction just proved applies.

## Scope and controls

The consumed packing argument uses distinct positive integers, not a
distribution assumption. Neither a 2-adic tape nor varying finite
realizers supplies that step. The known $3x-1$ and $5x+1$ cycles fail the H1 premise. No
uniform positive rate for $y_J/J$ is proved, only an unbounded subsequence.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
