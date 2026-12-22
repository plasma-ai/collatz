---
name: theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources
desc: |
  At a fixed shortcut time the reciprocal endpoint weights split
  into a periodic numerator cut off by height and a sum of paths
  from signed masses with all logarithmic moments. Through input
  exp(cn) the normalized endpoint law approaches the mixture of
  the first n sites on one path per component in total variation.
  The law leaves the number of components open.
tags: []
sources: []
id: L13901
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Let A push
  masses along T, h(y)=1/y, mu_n=A^n h and c=ln(4/3)/2.
  Components C under intersection of forward orbits have
  positive natural densities p_C summing to one. For any fixed
  z_C in each C the sum over y of absolute differences between
  (cn)^(-1) sum_(x<=exp(cn), T^n x=y) 1/x and
  sum_C (p_C/n) sum_(0<=j<n) [T^j z_C=y] tends to zero.
  For integers i,j,n>=0 define K_0=1 and
  K_(j+1)(y)=K_j(2y)/2+(3/2)[y=2 mod 3]K_j((2y-1)/3),
  omitting the second term unless integral. K_j has period
  3^j, mean one and values in [2^(-j),2^j]. The mean of
  abs(K_(j+1)-K_j) over 3^(j+1) consecutive sites is
  O_D((1+j)^(-D)) for every D>0. Set B_0=h and, for j>=1,
  B_j(y)=[y>3^(j-1)](K_j(y)-K_(j-1)(y))/y. Uniformly in X>=1
  the sum of abs(B_i) on [X,2X) is O_D((1+i)^(-D)).
  Put U_n=sum_(i=0)^n B_i, sigma_i=A B_i-B_(i+1)-[i=0]h,
  w_ix=abs(sigma_i(x)). Then mu_n=U_n+G_n, where
  G_n=sum_(0<=i<n) sum_(0<=j<n-i) A^j sigma_i.
  U_n(y)=K_min(n,ceil(log_3 y))(y)/y lies between
  y^(-1-a)/2 and 2 y^(-1+a), a=log_3 2. For each integer
  m>=0 both sum_(i,x) w_ix (1+i+ln x)^m and
  sum_(i,x with w_ix>0) w_ix (1+abs(ln w_ix))^m are finite.
  For every C, sum_(i>=0) sum_(x in C) sigma_i(x)=c p_C.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790]
created: 2026-12-15T20:30:02Z
updated: 2026-12-15T20:30:02Z
---

# theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_proof|_proof]]: Compare a shortcut step with a fair choice of height on a
full binary and ternary period. Cut the resulting differences
at their ternary scale. The component masses follow from
the change of a site cutoff. A finite set of restart paths
then suffices to remove the upper input tail.

***

**Weight each start by its reciprocal. At time $n$, the
starts through $e^{cn}$ give a mixture of the first $n$
sites of ordinary orbits, with an error tending to zero
after normalization.**

## Statement

On the positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
Write $Af(y)=\sum_{Tx=y}f(x)$, $h(y)=1/y$,
$\mu_n=A^n h$ and $c=\tfrac12\ln(4/3)$. Use brackets for
indicators, $\Delta_y$ for unit mass at $y$ and $\|\cdot\|_1$
for the sum of absolute masses. Two sites belong to the
same component if their forward orbits intersect, allowing
unequal times.

Every component $C$ has positive natural density $p_C$,
and $\sum_C p_C=1$. Fix a representative $z_C\in C$ for
each component. As the positive integer $n$ tends to infinity,
$$
 \left\|\frac1{cn}\sum_{x\le e^{cn}}\frac{\Delta_{T^n x}}x
       -\sum_C\frac{p_C}n\sum_{j=0}^{n-1}\Delta_{T^j z_C}
 \right\|_1\longrightarrow0.                                  \tag{1}
$$

The following decomposition holds for the full weights
$\mu_n$, with indices $i,j,n$ nonnegative integers.
Define
$$
 K_0=1,\qquad K_{j+1}(y)=\tfrac12 K_j(2y)
       +\tfrac32[y\equiv2\bmod3]K_j((2y-1)/3),                \tag{2}
$$
omitting the last term unless the argument is integral.
Put $B_0=h$ and define
$$
 \begin{aligned}
 B_j(y)&=[y>3^{j-1}]\frac{K_j(y)-K_{j-1}(y)}{y}
                                                  &&(j\ge1),\\
 U_n&=\sum_{i=0}^n B_i,\qquad
 \sigma_i=A B_i-B_{i+1}-[i=0]h,\qquad
 w_{ix}=|\sigma_i(x)|.
 \end{aligned}
$$
The signed masses have the component totals
$$
                \sum_{i\ge0}\sum_{x\in C}\sigma_i(x)=cp_C .
                                                                  \tag{3}
$$

Each $K_j$ has period $3^j$, mean one and bounds
$2^{-j}\le K_j\le2^j$. Write $\operatorname{av}$ for the
arithmetic mean on any common period of the functions
in the average, here $3^{j+1}$ consecutive positive
integers for the first estimate. For every $D>0$,
$$
 \operatorname{av}|K_{j+1}-K_j|\ll_D(1+j)^{-D},\qquad
 \sup_{X\ge1}\sum_{X\le y<2X}|B_i(y)|\ll_D(1+i)^{-D}.         \tag{4}
$$
With $a=\log_3 2$ one has
$$
 \begin{aligned}
 \mu_n&=U_n+G_n,\qquad
 G_n=\sum_{0\le i<n}\ \sum_{0\le j<n-i} A^j\sigma_i,\\
 \tfrac12 y^{-1-a}
 &\le U_n(y)=\frac{K_{\min(n,\lceil\log_3 y\rceil)}(y)}y
       \le 2y^{-1+a}.
 \end{aligned}                                                  \tag{5}
$$
For every integer $m\ge0$,
$$
 \sum_{i\ge0,\,x\ge1} w_{ix}(1+i+\ln x)^m<\infty,\qquad
 \sum_{\substack{i\ge0,\,x\ge1\\w_{ix}>0}}
       w_{ix}(1+|\ln w_{ix}|)^m<\infty.                      \tag{6}
$$

## What it says

The test of the endpoint in (1) can be any function of
modulus at most one and can change with $n$. The same
formula counts all returns on a cycle and all the
distinct sites on a path that never repeats. In (5)
each atom of $\sigma_i$ contributes its successive
positions for $n-i$ steps, beginning at the atom itself.
The summability in (6) allows absolute truncation of
these sources even with fixed powers of the logarithms.

## What it does not give

The mixture in (1) can depend on $n$. The formula gives
neither a bound on the time to meet the representative
of a component nor a determination of the density of
the component of one.

## Comparison

The
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|odd-return calculation in L13783, Sections 1–3]]
uses a periodic difference and signed masses, keeping
the sum of the gaps as a second coordinate. Here every
shortcut step counts as one unit of time. The
[proof](_proof.md) derives the corresponding difference,
its logarithmic moment bounds and the full endpoint
comparison in this convention.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument
by one writer (GPT-6) gave the reciprocal endpoint law.
A separate reader (GPT-6) checked that argument and
derived the signed source at shortcut times. A further
writer (GPT-6) derived the logarithmic moment estimates.
A second reader (GPT-6) checked the source and its
moments. Each reader was distinct from the writer of
the argument being checked and from the author of this
card. The card author (GPT-6) derived all the steps here
from the stated inputs, including the comparison on a
finite union of paths in the proof of (1). No step
relies on a reading of working notes alone. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the density of invariant sets and the support of
the law of the tilted minimum, used to obtain positivity
and total mass one for the component densities.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies two comparisons from its proof. Section 1
compares one departure with a fair choice of scale
in (4). Section 2 gives exact agreement after a stop
and a bounded delay at fixed restart height in (1).

## How to verify

Check the two integer interval lengths after the fair
choice in Section 1 of the proof. Both must give full
periods for the binary word and the ternary residue.
For (6) separate the first source and check the band
on which successive cutoffs disagree. For (3) take
the site bound to infinity at fixed averaging length.
For (1) check the positive part of the difference on
the restart paths and the order of the two limits.

## Roadmap

The decomposition, moment bounds and endpoint law are
proved at tier 0. Independent verification remains.
