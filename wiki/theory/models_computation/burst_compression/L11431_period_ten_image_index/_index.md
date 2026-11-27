---
name: theory/models_computation/burst_compression/L11431_period_ten_image_index
title: "A permanent index-eleven image for the period-ten word"
desc: "Exact polynomial preimages and a differentiated congruence determine a proper native image at every sufficiently large degree."
tags: []
sources: []
id: L11431
statement: |
  For epsilon_j=(1010010101)_(j mod 10), C_j=sum_(a<j)epsilon_a, n=9, M=162, c=6 and
  A_ik(Y)=Y^(binom(i-k,2)+C_(M+i-k)-C_M) on rows 1..9 and columns 6..18,
  let Lambda=ker A(8/9) intersect Z^13 and
  J_L={9^L R(8/9): R in Z[Y]^13, AR=0, deg R<=L}.
  For f=(0,6,0,4,5,7,0,9,10,9,10,10,0), every J_L is contained
  in ker(f:Lambda -> F_11). This kernel has index eleven in Lambda,
  and J_L equals it for every L>=120.
status: proved
tier: 0
depends_on:
  - L11430
created: 2026-10-29T07:40:00Z
updated: 2026-10-29T08:00:11Z
---

# A permanent index-eleven image for the period-ten word

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11431_period_ten_image_index/_proof|_proof]]: An exact left null vector modulo eleven gives the permanent restriction; integral polynomial certificates attain it.

***

Let $\epsilon_j$ be the period-ten word $1010010101\ldots$, with the
leftmost digit at $j=0$, and $C_j=\sum_{a<j}\epsilon_a$. Set
$n=9$, $M=162$, $c=6$, $u_h=\binom h2+C_{M+h}-C_M$ and
$A(Y)_{ik}=Y^{u_{i-k}}$ on rows $1,\ldots,9$ and columns $6,\ldots,18$.
Put $\Lambda=\ker A(8/9)\cap\mathbb Z^{13}$ and
$J_L=\{9^LR(8/9):R\in\mathbb Z[Y]^{13},AR=0,\deg R\le L\}$.
For

$$f=(0,6,0,4,5,7,0,9,10,9,10,10,0)$$

one has $J_L\subseteq\ker(f:\Lambda\to\mathbb F_{11})$ at every degree,
and equality holds for every $L\ge120$. This subgroup has index eleven.

**Current verification record.** Author-recorded, tier 0. The
[proof](_proof.md) uses exact finite certificates and a degree-independent
derivative obstruction. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/evidence/_index|The retained checker]]
verifies each polynomial preimage, the native word, both lattice indices
and the derivative identity. There is no independent or formal review.

**Dependency roles.** [[theory/models_computation/burst_compression/L11430_eventual_odd_image/_index|L11430 supplies nested
images]], so equality at degree 120 persists. The finite index is odd
and permits the selected parity: an explicit odd image vector has size
less than $2^{294}$, below $R_9=9^{82}2^{1296}$.

## Roadmap

The index determination is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/_index|The cofinal price problem]] remains open even though
this finite odd class is paid.
