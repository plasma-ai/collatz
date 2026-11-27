---
name: theory/g2_divergence/L4506_depth_envelope_h2_transfer/_proof
title: "A depth-envelope criterion for H2 transfer \u2014 argument"
desc: "Exact argument and scope of L4506."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# A depth-envelope criterion for H2 transfer — argument

***

The map satisfies $x_{k+s}+1\le(3/2)^s(x_k+1)$. Hence
$3d_{k+s}-2s\le3\log_2(x_k+1)+s(3\log_2(3/2)-2)$.
The coefficient of $s$ is negative, since $27<32$. The maximum
defining $D_k$ is therefore finite and attained. A maximizing time
$k+s$ is itself pd: a later improvement of its score would improve
the original maximum. Thus pd times are cofinal.

Splitting off $s=0$ gives
$D_k=\max(3d_k,D_{k+1}-2)$. At a non-pd time this implies
$D_{k+1}=D_k+2$. At a pd time of positive depth,
$d_{k+1}=d_k-1$, so $D_{k+1}\ge D_k-3$.

H2 immediately gives a cofinal bounded subsequence $D_k=3d_k$ at
its shallow pd times. Conversely, if H2 fails, pd depths eventually
exceed every prescribed bound. Given $M$, start at a pd time after
which every pd depth is greater than $(M+3)/3$. There $D_k>M+3$;
at each subsequent pd time the next envelope stays above $M$, and
at each non-pd time it increases by two. Thus $D_k>M$ eventually.
This proves $D_k\to\infty$ when H2 fails and establishes the equivalence.

For the proposed two orbits, the eventual depth inequality gives
$D_y(k)\le D_x(k)+3C$ for all sufficiently large $k$. The equivalence
now gives H2 transfer. This is a sufficient condition, not a claim
that arbitrary real-comparable affine outputs satisfy it. For example,
$x=2^j-2$ and $y=x+1$ have depths $0,j$, despite $y/x\to1$.

The proof uses the actual ternary growth and depth-drop rules; for the
quinary map the estimate $3\log_2(5/2)-2<0$ fails. On a bounded
signed cycle a similar transfer observation would imply no divergence
or source contraction. The statement supplies a transfer criterion only.
