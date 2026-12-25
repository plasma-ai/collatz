---
name: theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision
desc: |
  Offsets with different first gaps have an integrable product
  with a uniform power gain.
tags: []
sources: []
id: L15034
statement: |
  Use iid positive gaps g_i with P(g)=2^(-g) and sums s_i.
  Let Y_n=sum_(i=1..n) 3^(i-1) 2^(-s_i). On Z_3 set
  b_(n,g)(z)=3^n P(Y_n=z mod 3^n, g_1=g) and
  B_n=sum_(g!=h) b_(n,g)b_(n,h) over ordered pairs.
  For some e>0, sup_(n>=1) ||B_n||_(1+e)<infinity for Haar
  probability. [map: fair Syracuse offset]
status: proved
tier: 0
depends_on: [L13779, L14506]
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_proof|_proof]]: Split by the largest multiplier on each path. Close records
force a late meeting among a short list of translations.

***

**A collision has a bounded contribution from its first
unequal gaps.**

## Statement

Use the fair law and $Y_n$ of L13779. The functions $b_{n,g}$
retain the mass $2^{-g}$ of the specified first gap. The
sum $B_n$ counts ordered pairs with unequal first gaps. Its
first norm is $3^n$ times the probability of such a collision.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/split|Freund, SPLIT]] gives the estimate.
Including equal gaps would make even the first norms grow
linearly by L13779. L14506 supplies a trit estimate used
with the duration retained.

## How to verify

See `ph_fair_mixed` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The first gap in the offset is the last gap in forward time.
