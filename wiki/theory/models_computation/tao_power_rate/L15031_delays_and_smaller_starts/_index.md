---
name: theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts
desc: |
  The rate at four measures worst delays. Meetings with
  smaller starts preserve the critical moment orders.
tags: []
sources: []
id: L15031
statement: |
  On P all starts or the basin of 1 use time t and benchmark
  L of L15027. Write a for the supremum of decay powers of
  (L-H_n)_+ and b for the infimum of powers bounding t(x)
  on P. For any g(x)=x^o(1) at least 1+floor(log_2 x), let
  D be the starts in P without a meeting with a smaller start
  through g(x) steps on both paths, allowing unequal dates.
  The supremum of positive p with sum_D t(x)^p/x finite is a.
  At weight x^(-u), u>1, this gives the unrestricted supremum
  on P. With delta=1-s_0>0.0917 from the distinct image bound
  L13799, delta/b<=a<=1/b. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13799, L14130, L15027]
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15031_delays_and_smaller_starts/_proof|_proof]]: Join the two paths along a decreasing chain and compress
equal dates. Apply the image bound on an enlarged horizon.

***

**Smaller starts may join at a different time.**

## Statement

Let $r(x)$ be the least $\max(i,j)$ for $T^i x=T^jy$ with
$0<y<x$, infinite if absent. With $g$ as in the statement
one may use $r(x)>g(x)$ or the absence of a strictly smaller
site through $g(x)$ to test the threshold. Use zero for an
empty supremum of positive orders and infinity for an empty
infimum. At $u>1$ the common threshold $\Theta(u)$ satisfies
$$
 a+(u-1)/b\le \Theta(u)\le
       \min\{u/b,\ a(1+(u-1)/\delta)\}.
$$
At $g_0(x)=1+\lfloor\log_2 x\rfloor$, if
$\sum r(x)^v/x$ is finite over $x\in P$, $x>2$, $r(x)>g_0(x)$,
then with $B=4.12$, $p=\min(v,(B+v)/(B+1))$ and
$S(X)=\max_{x\in P,\ x\le X}t(x)$,
$$
                \sum_{k\ge1}2^{-k}S(2^k)^p<\infty .
$$
Here $v>0$. In particular $v=1$ gives $S(X)=o(X)$.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/distance|Freund, PRESSURE and DISTANCE]]
proposes the meeting test and the summable distance implication.
The image bound L13799 improves the exponent comparison on
an enlarged horizon. It does not give that count at $g_0$.

## How to verify

Read `arrival_smaller_start` and `arrival_partner_time` in
`paper/parts/p01_one_random_start/arrival_time.tex` together
with `lem_irrationality_log3_2` for the logarithmic form.
The use of L13799 gives no effective onset.
