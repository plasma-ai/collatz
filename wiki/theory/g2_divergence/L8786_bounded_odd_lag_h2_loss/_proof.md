---
name: theory/g2_divergence/L8786_bounded_odd_lag_h2_loss/_proof
title: "Bounded odd-clock lag can destroy formal H2 \u2014 argument"
desc: "Exact argument, scope and controls at author standing."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Bounded odd-clock lag can destroy formal H2 — argument

***

Let $r_j=14\cdot2^j$ and $F=1110110$. Concatenate the blocks
$$
X_j=1^{r_j}0\,1^{r_j}0\,F^{3r_j/7},\qquad
Y_j=0\,1^{2r_j}0\,F^{3r_j/7}.
$$
Both lengths equal $5r_j+2$. The one at an input first-run position is
shifted by one; all later ones in the block are unchanged. The lag is
therefore in $\{0,1\}$ and prefix odd-count differences are in $\{-1,0\}$.
Every three input bits contain at least two ones, giving
$P_X(t)\ge(9/8)^{\lfloor t/3\rfloor}/4$ and $P_Y(t)\ge P_X(t)/3$.
Both multipliers grow exponentially and both additive height sums converge.

Let $A_j$ be the block beginning and $t_j=A_j+2r_j+1$ its second input
zero. The first filler run has depth three at distance one, contributing
seven to $D_X(t_j)$. Other filler depths are at most three. Every subsequent
deep run of length $r_i$ begins at distance at least $3r_i/2+1$, so its
score is at most minus two; its second run begins still later.
Thus the complete, not truncated, envelope satisfies $D_X(t_j)=7$.

At any output time $A_j+h$ in block $j$, the next block's deep run has
length $4r_j$ and begins at $A_j+5r_j+3$. Therefore
$$
D_Y(A_j+h)\ge12r_j-2(5r_j+3-h)\ge2r_j-6.
$$
This tends to infinity uniformly over each block. The envelopes at each
fixed time are finite: $A_j=5(r_j-14)+2j$ and the scores of the merged
deep starts equal $-4r_j+138-4j+2t$, tending to minus infinity.

Every deleted gap merges depths $r_j,r_j$, so no finite deep-run guard
holds. This demonstrates the need for that guard in L8785, even with real
growth and finite height. It is a formal-word counterexample only, not a
divergent ordinary integer, and supplies no counterexample to L528.
