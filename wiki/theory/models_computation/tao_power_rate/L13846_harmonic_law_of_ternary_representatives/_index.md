---
name: theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives
desc: |
  For fair inverse gaps use the least positive odd
  representative of the ternary offset. Weight by
  the reciprocal real error. Its logarithmic rate
  distinguishes the cycle of one, and an interior
  moment of the relative error tests escape.
tags: []
sources: []
id: L13846
statement: |
  For independent gaps with Pr(g=a)=2^(-a), a>=1, write
  H_i=sum_(l<=i) g_l and Y=sum_(i<=k) 3^(i-1)2^(-H_i).
  Let r be odd in [1,2*3^k) with r=Y mod 3^k. Use D=1-Y/r,
  U=-ln(D)/k, M=3^k/(r-Y), beta=1-(log_2 3)/2. For each
  cycle C of odd returns let d_C be the natural density of
  its basin and chi_C the mean ln(1+1/(3x)) on the cycle.
  There is a measure xi on [c,1) for some absolute c>0
  with total mass equal to the natural density of escape.
  The finite measure of (D,U) weighted by M/(k ln 2) converges weakly
  to mass 1-beta at (1,0), plus beta times the sum of
  xi on the first axis and, for each C, mass d_C uniform
  on {0} times [0,chi_C]. In particular 3^k E[Y/r^2]=o(k)
  on a subsequence iff there is no escape. Full convergence
  holds iff E[M U]/(k ln 2) has upper limit beta ln(4/3)/2.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13817]
created: 2026-12-13T16:14:34Z
updated: 2026-12-13T16:28:38Z
---

# theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_proof|_proof]]: Unfold the representative into a harmonic sum
on odd inputs. At the first visit to a fixed
small set compare the remaining number of odd
returns with the initial binary height.

***

**The same finite sample detects cycles in one
coordinate and escape in the other.** The real
offset and the ternary representative must use
the same gaps.

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ and its return $S$ on
positive odd integers. Take independent positive
integer gaps with $\Pr(g_i=a)=2^{-a}$. Put
$$
 H_i=\sum_{l\le i}g_l,\qquad
 Y=\sum_{i=1}^k3^{i-1}2^{-H_i},\qquad
 r\equiv Y\bmod3^k,\quad r\text{ odd},\quad 1\le r<2\cdot3^k.
$$
For $k\ge1$ define
$$
 D=1-Y/r,\qquad U=-k^{-1}\ln D,\qquad
 M=\frac{3^k}{r-Y},\qquad
 \beta=1-\tfrac12\log_2 3,\quad \lambda=\ln(4/3).
$$
Then $0<D<1$ and $0<U\le\lambda$.
For each cycle $C$ of $S$ let $d_C$ be the natural
density of the positive integers entering it after
removing initial factors of two, and put
$$
       \chi_C=\frac1{|C|}\sum_{x\in C}\ln(1+1/(3x)).
$$
Write $e$ for the natural density of escape to infinity
and $\rho$ for the density visiting one.

There is a measure $\xi$ of mass $e$ carried by
$[c,1)$ for some absolute $c>0$ such that for each
continuous $F$ on $[0,1]\times[0,\lambda]$,
$$
 \begin{aligned}
 \lim_{k\to\infty}\frac{\mathbb E[M F(D,U)]}{k\ln2}
  &=(1-\beta)F(1,0)+\beta\int F(q,0)\,d\xi(q)\\
  &\quad+\beta\sum_C d_C\int_0^1 F(0,s\chi_C)\,ds .
 \end{aligned}                                                 \tag{1}
$$
For every $\ln(16/15)<u<\lambda$,
$$
 \lim_{k\to\infty}
 \frac{\mathbb E[M{\bf1}_{r=1,\ U>u}]}{k\ln2}
                  =\beta\rho(1-u/\lambda).                    \tag{2}
$$
In particular
$$
 \begin{aligned}
 \lim_{k\to\infty}\frac{\mathbb E[MU]}{k\ln2}
       &=\frac{\beta}2\sum_C d_C\chi_C\le\frac{\beta\lambda}2,\\
 \lim_{k\to\infty}\frac{3^k\mathbb E[Y/r^2]}{k\ln2}
       &=\beta\int q(1-q)\,d\xi(q).
 \end{aligned}                                                 \tag{3}
$$
Equality in the first bound is equivalent to convergence
of every positive integer to the cycle of one. Vanishing
of the second limit is equivalent to absence of escape.
A subsequence suffices in either test.

## What it does not give

The law does not show that the mixed moment
$\mathbb E[M D(1-D)]/(k\ln2)$ tends to zero.
Nor does it give a lower bound matching the upper
bound in the first line of (3).

## Comparison

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]] uses the increment of a reciprocal
error at one to detect the same basin. Here a joint
limit separates mass by cycle rate and records the
surviving product on escape. Equal rates contribute
one combined mass. The comparison covers
harmonic weights, positive representatives, real
offsets and cycle rates in the ledger, theory,
research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] supplies the component probabilities
and tightness of the tilted minimum.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]] gives the law of a first visit to
a finite set and concentration of its time.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]] gives positive density from a single
exception.

## How to verify

Check the weights in the inverse bijection and the
odd restriction in the shell averages. At the first
small site keep the actual remaining number of returns
before separating the two coordinates.

## Roadmap

- [x] Derive the joint limit and the two tests.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the extremal values in (3).
