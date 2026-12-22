---
name: theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals
desc: |
  The first-arrival count and the full predecessor count have
  exponential base 4/3 uniformly over positive roots prime to
  three. The full count also has an exact limiting mean at
  fixed depth. The bounds leave subexponential factors open.
tags: []
sources: []
id: L14149
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. Let U_3 be
  the positive integers prime to three. For integers H>=0 and
  y>=1 let P_H(y) be all positive x with T^H x=y and P^flat_H(y)
  those with T^i x different from y for every 0<=i<H as well.
  For every epsilon>0 there is H_0 such that for all integers
  H>=H_0 and every y in U_3,
  (4/3)^((1-epsilon)H) <= #P^flat_H(y) <= #P_H(y)
  <= (4/3)^((1+epsilon)H). As H tends to infinity,
  H^(-1) log_2 #P^flat_H(y) and H^(-1) log_2 #P_H(y) both
  tend to log_2(4/3) uniformly in y in U_3.
  For each fixed H the average of #P_H(y) over y in U_3 with
  y<=Y tends to (3/2)(4/3)^H-1/2 as Y tends to infinity.
  For each count, the binary logarithms of its minimum and
  maximum over y in U_3, divided by H, tend to log_2(4/3).
  For every y divisible by three and every H>=0, P_H(y)={2^H y}.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148]
created: 2026-12-20T04:58:39Z
updated: 2026-12-20T04:58:39Z
---

# theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_proof|_proof]]: Use a constant profile and a final path of at most five steps
for the lower bound. Bound the full count by the largest
ternary offset mass and compute its mean by residue classes.

***

**First arrivals and all predecessors have the same exponential
growth rate uniformly over the roots prime to three.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and put
$U_3=\{y\ge1:3\nmid y\}$. For integers $H\ge0$ and $y\ge1$ let
$$
 P_H(y)=\{x\ge1:T^Hx=y\},\qquad
 P^\flat_H(y)=\{x\in P_H(y):T^ix\ne y\text{ for }0\le i<H\}.
$$
For every $\epsilon>0$ there is $H_0(\epsilon)$ such that for all
$H\ge H_0(\epsilon)$ and $y\in U_3$,
$$
 (4/3)^{(1-\epsilon)H}
 \le\#P^\flat_H(y)\le\#P_H(y)\le(4/3)^{(1+\epsilon)H}.
$$
Thus as $H\to\infty$, uniformly for $y\in U_3$,
$$
 \frac1H\log_2\#P^\flat_H(y)\to\log_2(4/3),\qquad
 \frac1H\log_2\#P_H(y)\to\log_2(4/3).
$$
For each fixed $H$ the full count has mean
$$
 \lim_{Y\to\infty}
 \frac{\sum_{y\le Y,\ y\in U_3}\#P_H(y)}
      {\#(U_3\cap[1,Y])}=\frac32(4/3)^H-\frac12.
$$
The two minima satisfy
$$
 \lim_{H\to\infty}\frac1H\log_2\min_{y\in U_3}\#P^\flat_H(y)
 =\lim_{H\to\infty}\frac1H\log_2\min_{y\in U_3}\#P_H(y)
 =\log_2(4/3).
$$
Both limits hold with maxima in place of minima as well.
If $3\mid y$ then $P_H(y)=\{2^Hy\}$ for every $H\ge0$.

## What it says

The rate includes first visits to one and to even roots
prime to three. The root may vary with $H$.

## What it does not give

The bounds allow factors of size $2^{o(H)}$. They give no
constant-factor estimate for either count at an individual root.

## What was on file and what is new

[Garcia-Labiad's preprint, Theorem 1.3 and Corollary 1.4](https://doi.org/10.5281/zenodo.24295035)
gives the extremal rates for the pruned and full trees.
Its Theorem 1.5 treats geometric gaps. The ledger's L14047
includes the rates here at weight one. This proof uses strict
paths for first visits and computes the full mean separately,
including starts divisible by three.

## Standing

Proved, tier 0. This is `corollary_f1_rootwise_growth` in
`paper/parts/front_matter/introduction.tex`.

**Dependency roles.** A constant profile in
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
gives strict arrivals at odd roots prime to three. A final path
extends this to all of $U_3$. The accompanying paper proves
`prescribed_histories_maximum_atom` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
It bounds the mass of each ternary residue and gives the
uniform upper bound. The proof computes the mean directly
from the residue of each word.

## How to verify

In [[theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_proof|the proof]]
check the final path at $y=1$ and the strict inequalities
before it. For the upper bound check the probability of each
reversed word and the sum over odd counts. In the mean
calculation count the all-even word separately and let $Y$
grow at fixed $H$.

## Roadmap

The uniform rates, the extremal rates and the mean are established.
