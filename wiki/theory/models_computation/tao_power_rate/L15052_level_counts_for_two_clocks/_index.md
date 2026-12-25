---
name: theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks
desc: |
  A summable series of changes at individual digits gives
  the normalized size at a typical root and an expansion
  at each prescribed odd count.
tags: []
sources: []
id: L15052
statement: |
  Let f_p be the infinite offset density in L14506. At a
  ternary root use the full shortcut count n_(H,j) with j
  odd moves in H steps, or prune starts divisible by three.
  Set D_(H,j)=kappa 3^j n_(H,j)/binom(H,j), kappa=1 or 3/2
  respectively. For a=0,1 sum the products of D_(H,j) and
  the binomial masses b_(H,j)(p) over H+aj=K. This sum and
  all its fixed p derivatives converge to those of
  f_p/(1+ap) faster than every inverse power of K. For x=j/H
  we have D_(H,j)=f_x-x(1-x)f''_x/(2(H-1))+O(H^(-2)).
  Uniform on compact subsets of (0,p_*) with integrable
  pointwise bounds. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L14506, L15033]
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_proof|_proof]]: Keep elapsed time when replacing one trit. Iterate the
binomial recurrence and condition on a prescribed total
using centered products without replacement.

***

**The total count has much smaller error than an individual layer.**

## Statement

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$. Use the density
$f_p$ in L14506 relative to Haar probability on all of
$\mathbb Z_3$. Let $p_*$ be the positive solution of
$H_2(p)=p\log_2 3$. Count the length $H$ inverse words
with $j$ odd moves at $y$ by $n_{H,j}(y)$. In the pruned
case require the starting value in forward order to be
prime to three. Set $\kappa=1$ for the full count and
$\kappa=3/2$ for pruning. Put

$$
 D_{H,j}=\kappa\,3^j n_{H,j}/\binom Hj,\quad
 b_{H,j}(p)=\binom Hj p^j(1-p)^{H-j},\quad
 Z_K(p)=\sum_{H+aj=K} b_{H,j}(p)D_{H,j}.
$$

In shortcut time at depth $N$ use $a=0$, $K=N$ and root
$y$. In ordinary time at depth $N$ and even root $z$ use
$a=1$, $K=N+1$ and $y=z/2$. Append the halving $z\mapsto y$
to make all odd steps part of shortcut steps. Every expanded
path ends in this halving. An odd ordinary root first doubles
in inverse order. The formulas describe the root tests by
congruences even on ternary units with no ordinary representative
specified. With $q=1-p$ the sum $Z_K$ is $\kappa q^K$ times
the total at weight $t=3p/q^{1+a}$ per odd step.

There is a version of $f_p$ smooth in $p$ almost everywhere.
For $p$ in any fixed compact interval $I\subset(0,p_*)$,
$d$ a nonnegative integer and $A>0$,

$$
      \partial_p^d(Z_K-f_p/(1+ap))=O_G(K^{-A}).
$$

Let $B_1,\ldots,B_H$ be a uniform binary word of count $j$.
Write $M_d(p;H,j)=\mathbb E\prod_{i=1}^d(B_i-p)$ and $M_0=1$.
At $x=j/H\in I$, for any fixed integer $L\ge1$,

$$
      D_{H,j}=\sum_{d<2L} M_d(x;H,j)f_x^{(d)}/d!+O_G(H^{-L}).
$$

Here $O_G(u)$ means a bound $G(y)u$ uniform in the indicated
parameters. One can take $G\in L^{r+\eta}$ for some $\eta>0$
whenever $1\le r<\infty$ and $f_p\in L^r$ throughout $I$.
In particular $r=1$ works, and $r=2$ works below $1/2$.

## Standing

**Dependency roles.** L14506 provides the digit errors at
fixed duration and the local gain in integrability. L15033
gives the range in second norm. Garcia-Labiad proves the
[[../library/garcia_labiad_2026_quantitative_limit_laws/theorem_1_1|limits for equal weights in both clocks]].
Bobčík proves the [[../library/bobcik_2026_exact_depth_asymptotics/theorem_3_1|joint size and count estimate]]
for the pruned shortcut tree at equal weights. The comparisons
use the stated theorems. The expansion here is derived from
the digit estimates with duration retained.

## How to verify

Read `ph_level_density` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
At equal weights the biases are $1/4$ and $(5-\sqrt{21})/2$.
For unit roots convert from the density on the whole ring
to that on the units by multiplying by $2/3$.

## Roadmap

The pointwise conclusion does not give the asymptotic
at the prescribed root one.
