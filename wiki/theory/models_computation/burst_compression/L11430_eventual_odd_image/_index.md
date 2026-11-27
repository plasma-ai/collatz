---
name: theory/models_computation/burst_compression/L11430_eventual_odd_image
title: "Eventual odd index of a terminal polynomial image"
desc: "A normalized determinant with unit constant gives a full odd clearing multiplier; the nested evaluated images stabilize at finite odd index."
tags: []
sources: []
id: L11430
statement: |
  For every binary word with C_j=sum_(a<j)epsilon_a, n>=2, M>=2n and 2<=c<=n satisfying
  epsilon_(M+1-c)>=epsilon_(M-c), let A_ik(Y)=Y^(binom(i-k,2)+C_(M+i-k)-C_M)
  on rows 1..n and columns c..2n. For s=9 or 25, q=8/s, and
  Lambda=ker A(q) intersect Z^(2n-c+1), the images
  J_L={s^L R(q): R in Z[Y]^(2n-c+1), AR=0, deg R<=L} are nested.
  There are L0 and a nonzero odd integer d with d Lambda contained in J_L0.
  Thus J_L stabilizes at finite odd index in Lambda and its stable image
  maps onto Lambda/2Lambda. No height or stabilization-degree bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T08:00:11Z
---

# Eventual odd index of a terminal polynomial image

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11430_eventual_odd_image/_proof|_proof]]: Convex assignment isolates a unit lowest pivot term, and an integral Cramer graph gives the finite odd index.

***

Fix a binary word, let $C_j=\sum_{a<j}\epsilon_a$, and choose integers
$n\ge2$, $M\ge2n$ and $2\le c\le n$ with
$\epsilon_{M+1-c}\ge\epsilon_{M-c}$. Put $m=2n-c+1$ and

$$u_h=\binom h2+C_{M+h}-C_M,\qquad
A(Y)_{ik}=Y^{u_{i-k}}\quad(1\le i\le n,\ c\le k\le2n).$$

For $s\in\{9,25\}$ set $q=8/s$,

$$\Lambda=\ker A(q)\cap\mathbb Z^m,\qquad
J_L=\{s^LR(q):R\in\mathbb Z[Y]^m,\ AR=0,\ \deg R\le L\}.$$

The groups $J_L$ are nested. There exist an integer $L_0$ and a nonzero
odd integer $d$ with $d\Lambda\subseteq J_{L_0}$. Consequently they
stabilize to a full-rank subgroup $J_\infty$ of finite odd index in
$\Lambda$, and $J_\infty$ maps onto $\Lambda/2\Lambda$.

**Current verification record.** Author-recorded, tier 0. The
[proof](_proof.md) retains the complete multiplier $d$ and gives no
height bound for a representative. No independent or formal verification
is claimed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|The finite checks]] replay the graph
at both denominators and test its declared size.

This result supplies eventual parity existence only. A nontrivial odd
index can persist: [[theory/models_computation/burst_compression/L11431_period_ten_image_index/_index|the period-ten example]]
has index eleven at every degree at least 120.

## Roadmap

The stated existence and stabilization are closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|The remaining supplier]] must bound a selected odd
integer vector in the actual image at cofinally many orders. Oddness of
the index supplies no such bound.
