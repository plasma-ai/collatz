---
name: theory/g1_tower/L3497_critical_h1_bounded_truncations/_proof
title: An H1 word with bounded primitive truncation gains — proof
desc: |
  Complete critical-density construction and uniform truncation bound.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# An H1 word with bounded primitive truncation gains — proof

Let $a=\log_2(3/2)$ and write $\delta_j=aS_j-E_j$.
The parity-constrained floor gives $0\le\delta_j<2$. Therefore

$$
g_j=ad_j+\delta_j-\delta_{j+1},\qquad |g_j-ad_j|<2.
$$

Since $d_j\ge4$ and $4a>2$, $g_j>0$. Its parity is odd by the definition
of $E_j$. The deposits satisfy $1+\sum_{n\le S_j}f_n=2^{E_j}$, the literal
word coefficient rule.

At anchor time $t_j=S_j+E_j$, the depth is $d_j$. The absolute discounted
scores $3d_j-2t_j$ strictly decrease: $d_{j+1}-d_j\le1$, whereas
$t_{j+1}-t_j=d_j+g_j\ge5$. Scores decrease by five at each step inside
an odd run. Every zero point is dominated by the next anchor, since its
distance to that anchor is at most $g_j$ and

$$
3d_{j+1}-2g_j>(3-2a)d_j-4>0.
$$

Consequently a point of remaining odd-run depth $u$ in run $j$ is pd
exactly when its score dominates the next anchor:

$$
3u\ge3d_{j+1}-2(u+g_j),\quad\text{equivalently}\quad
5u\ge3d_{j+1}-2g_j.
$$

All later anchors have smaller absolute scores. Thus every pd depth exceeds
$((3-2a)d_j-4)/5$, which tends to infinity. Times grow at least linearly
in $j$, whereas depths grow logarithmically, so the discounted scores tend
to minus infinity. Future maxima are finite and attained. The anchors
are themselves pd, giving cofinal pd times. This is the tending H1
condition, not merely unbounded depth.

Set $A_j=2^{S_j+E_j}/3^{S_j}=2^{-\delta_j}$; then $1/4<A_j\le1$.
For $j\ge1$ the real deposit equals

$$
f_{S_j}(2/3)^{S_j}=A_j(1-2^{-g_{j-1}})\in(1/8,1).
$$

Hence $j/8\le F_{S_j}\le j$ and the real partial sums diverge.
At $S_j$ the pair $(3^{S_j},3^{S_j}F_{S_j})$ is primitive. For $j\ge1$
all earlier deposits in its second coordinate are divisible by $3$,
while the last deposit is not: $g_{j-1}$ is odd, so
$2^{g_{j-1}}-1$ is nonzero modulo $3$. At $j=0$ the pair is $(1,0)$.

The remaining dyadic tail has its unique lowest-order term at $S_{j+1}$,
with valuation $S_{j+1}+E_j$. Later deposits have strictly larger
valuation. Thus the primitive pair gain is exactly

$$
G_j=\frac{2^{S_j+E_j+d_j}}{3^{S_j}(1+F_{S_j})}
=\frac{2^{d_j}A_j}{1+F_{S_j}}
\le\frac{128(j+1)}{j+8}<128.
$$

Here $2^{d_j}\le16(j+1)$. For any cutoff
$S_j\le n<S_{j+1}$, the unreduced pair is $3^{n-S_j}$ times this same
pair. Full primitive division leaves exactly the same gain, so the bound
covers every cutoff and all odd content.

This is a formal-word counterexample to using H1 and divergent real
partial sums as sufficient input for unbounded single-truncation gain.
It makes no claim that the word has a positive integer realizer and
places no upper bound on other nonlinear certificate constructions.
