---
name: theory/g2_divergence/native_remainder/L9139_count_cone_consumer/_proof
title: Proof of growth and full-future depth from a count cone
desc: Products give growth, and a long one-run would force a drop incompatible with the two sides of the future cone.
tags: []
sources: []
created: 2026-10-28T06:43:00Z
updated: 2026-10-28T06:43:00Z
---

# Proof of growth and full-future depth from a count cone

Write $\lambda=243/128$. From any indicated anchor $i$, the homogeneous
product over the next $7k$ steps is exactly

$$
\lambda^k3^{-(K_{i+k}-K_i)}
\ge3^{-c}(\lambda/3^\gamma)^k\longrightarrow\infty.
$$

The shifted map has nonnegative forcing. Thus these products bound the
actual states below by a positive multiple tending to infinity. Each of
the six possible intervening steps decreases a state by at most a factor
of two. The entire literal orbit therefore diverges.

For the depth bound, start a run of ones at native time $7i+r$ and put
$q=\lfloor r/7\rfloor$. A run of length $d=v_2(Z(7i+r))$ contains
$m$ complete aligned seven-letter blocks, apart from at most six letters
at each edge, so $d\le7m+12$. These blocks begin at a relative block
index $l\le q+1$. On them $K$ drops by exactly $2m$. The two sides of
the cone, both measured from the same $i$, imply

$$
2m=K_{i+l}-K_{i+l+m}\le\gamma(q+1)+c+b.
$$

If the run contains no complete block the same upper bound for $d$
holds. Consequently, for every $r\ge0$,

$$
3d-2r\le(21\gamma/2-14)q+36+(21/2)(\gamma+b+c)
\le D_*.
$$

Here $\gamma<\kappa<1<4/3$ makes the coefficient of $q$ negative.
Thus the supremum defining $D(7i)$ is finite and bounded by $D_*$.

The bounded-envelope lemma in
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|L9134]]
now supplies cofinal pd points with $D\le D_*+3$. For clarity, at a
non-pd time the envelope rises by two on the next step. A downward
crossing has a pd predecessor and drops by at most three. If bounded
envelopes occur cofinally, either sufficiently late envelopes stay below
the bound or such crossings occur cofinally; both cases supply the stated
pd points. Division by three gives the claimed integer depth bound.

## The stronger zero budget implies this cone

For a binary source, write $U_k,V_k$ for source and output zero positions,
indexed from zero. Its input words give

$$
3k+12/7\le(6/7)U_k\le3k+18/7.
$$

If $|V_k-(6/7)U_k|\le B_0$, the same inequalities for $V_k$ hold with
errors $-B_0,+B_0$. Count zeros strictly before time $7i$. After the
first zero, the bounding two adjacent zero positions give

$$
-6/7-B_0/3\le K_i-i/3\le3/7+B_0/3.
$$

It follows that the count cone holds at every sufficiently late anchor
with $\gamma=1/3$ and $b=c=9/7+2B_0/3$. The strict product margin is
the exact inequality $\lambda^3>3$. For the original-height budget,
$B_0=(\log_2 r)/2$, so these constants are paid by the fixed original.
This is an implication from the unproved budget, not a proof of it.
The count cone itself allows varying long-term slope and requires good
anchors only cofinally.

## Controls and verification record

For $3x-1$, use $z=x-1$: the zero branch is $(z-1)/2$. Its cycle
$4,6,9$ has count cone $\gamma=1/3$, $b=c=2/3$, but negative forcing
invalidates the product lower bound. The
[[research/g2_native_remainder/evidence/_index|evidence]] replays this
control. For $5x+1$, the shift $z=3x+1$ has nonnegative forcing too;
a suitable count cone can imply growth there and does not exclude that
map's possible divergent orbits. The binary remainder construction uses
the separate plus-three fact $256-243>0$, which fails for five.

Author-recorded analytic proof, with no independent review or formal
verification. One positive ordinary original fixes the whole sequence
$K_i$. A cone on a sequence of unrelated finite CRT sources would not
meet the hypothesis.
