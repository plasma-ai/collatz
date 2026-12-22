---
name: theory/g2_divergence/L14060_oscillation_of_balanced_counts
desc: |
  At one and every periodic site, both signs of the dyadic
  count difference recur with bounded gaps.
tags: []
sources: []
id: L14060
statement: |
  Let T be the positive shortcut map, J its odd count and
  R_m=(4/3)^m. For m>=8 and fixed positive y, let B_m(y) be
  m^(3/2)/(R_m y) times the number of starts x between R_m y/m
  and 4 R_m y/m with T^(2m)x=y and J_(2m)(x)=m.
  At y=1 this equals f(ln m)+o(1) for a strictly positive,
  continuous nonconstant function of period ln(4/3) and
  mean 3 rho/(2 sqrt(pi)), where rho is the density reaching
  one. At every periodic site the period of the corresponding
  profile is P ln 2 - K ln 3 for shortcut period P with K odd
  sites. Both signs of B_(2m)-B_m occur with fixed positive
  margins and bounded gaps in k along m=2^k. At every
  nonperiodic site the counts vanish. There are no extra
  cycles iff the dyadic difference has nonpositive upper
  limit for each fixed positive y=5 mod 12. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13807, L13826, L13889]
created: 2026-12-17T15:01:58Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14060_oscillation_of_balanced_counts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14060_oscillation_of_balanced_counts/_proof|_proof]]: Retain the first-visit correction at fixed date and odd count.

***

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Let $J_n(x)$
count the odd departures before date $n$. Put $R_m=(4/3)^m$ and
$c=\tfrac12\ln(4/3)$. For integers $m\ge8$ and $y\ge1$ put
$$
 B_m(y)=\frac{m^{3/2}}{R_m y}
 \#\left\{x\ge1:T^{2m}x=y,\ J_{2m}(x)=m,\
               \frac{R_m y}{m}\le x\le\frac{4R_m y}{m}\right\}.
$$
Equivalently count the lists $0\le i_1<\cdots<i_m<2m$ satisfying
$$
 U=\sum_{j=1}^m3^{m-j}2^{i_j}\equiv4^m y\pmod {3^m},\qquad
 \frac1m\le1-\frac{U}{4^m y}\le\frac4m.
$$

Let $\rho$ be the natural density of starts reaching one. There is
a strictly positive continuous nonconstant periodic function $f_1$
with period $\ln(4/3)$ and mean $3\rho/(2\sqrt\pi)$ such that
$$
                 B_m(1)=f_1(\ln m)+o(1).                       \tag{1}
$$
The same conclusion holds at every fixed site $y$ of any cycle $C$
with $f_y$ in place of $f_1$, period $\Lambda=P\ln2-K\ln3$ and
mean $3cp_C/(\sqrt\pi\Lambda)$. Here $P$ is the least shortcut period,
$K$ the number of odd sites and $p_C$ the natural basin density.
At two the profile is the same as at one.

For each such $y$ there are $\epsilon>0$ and an integer $H_0\ge1$
such that every sufficiently late block of $H_0$ consecutive
exponents $k$ contains both an index with
$$
               B_{2^{k+1}}(y)-B_{2^k}(y)>\epsilon              \tag{2}
$$
and an index with the difference below $-\epsilon$. The constants
may depend on $y$. For every nonperiodic $y$ the count is zero
for all $m\ge8$. Consequently there are no extra cycles if and only if
$$
    \limsup_{k\to\infty}\big(B_{2^{k+1}}(y)-B_{2^k}(y)\big)\le0
                \quad\text{for each fixed }y\equiv5\pmod {12}.
$$
## Roadmap

The one-sided bound remains open. It would leave escape open.
