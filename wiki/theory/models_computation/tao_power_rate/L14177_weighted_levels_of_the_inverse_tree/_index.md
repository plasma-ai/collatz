---
name: theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree
desc: |
  An odd move has weight t. The largest inverse level
  changes rate at 3/2. The least and typical levels change
  later at a threshold given by entropy. The weight 1/3
  gives the spectral radius on the Bergman quotient.
tags: []
sources:
  - "V. Béhani, Linear dynamics of an operator associated to the Collatz map (2023), Question 4.1 and Proposition 4.2"
  - "A. Garcia-Labiad, The growth of 3x+1 trees (2026), Theorem 1.5"
  - "A. Skryl, The exact inverse cost and entropy of Collatz paths (2026), Theorem 2"
  - "A. Garcia-Labiad, Exact totals and moment spectra for Collatz inverse trees (2026), Theorem 1.1 and section 9"
  - "u/lyapunov_weaver, Full-delay first landings and passage to low Collatz values (2026), supplement B, equations (1) and (4)"
id: L14177
statement: |
  Take T(2v)=v, T(2v+1)=3v+2 on positive integers.
  For H>=1 sum t^j over T^H x=y, j the number of odd
  departures and t>0 fixed. The Hth root of the maximum
  over positive y tends to max(1+t/3,t). Over y prime to
  three the Hth root of the minimum tends to R(t), equal
  to 1+t/3 for t<=3p_*/(1-p_*) and t^p_* above, where
  p_* in (1/2,1) solves H_2(p)=p log_2 3 for binary entropy.
  Except on O(H^(-1/2)) of the invertible classes modulo
  3^H the Hth root tends to R(t) uniformly. On the same
  classes, under normalized weights the odd fraction is
  within any fixed epsilon>0 of min(t/(3+t),p_*) except
  with probability exponentially small in H. These minimum
  and typical assertions also hold on counting only first
  visits from sources prime to three. The operator mapping
  w^x to w^(T x) on the Bergman disk space modulo 1,w,w^2
  has spectral radius sqrt(20/9). [map: shortcut T]
status: proved
tier: 0
depends_on: [L14148]
created: 2026-12-22T19:46:55Z
updated: 2026-12-22T20:25:43Z
---

# theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_proof|_proof]]: Use the largest mass of a geometric offset for the maximum
and a first moment for the typical upper bound. The squared
operator norm is a weighted full level times 2^H.

***

**The largest weighted level and the level at a typical root
change exponential rate at different weights.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ and count odd departures in
the first $H$ steps by $J_H$. For fixed $t>0$ write
$$
 W_H(y,t)=\sum_{x\ge1:T^Hx=y} t^{J_H(x)}.
$$
Write $U_3$ for the positive integers prime to three. Use binary
entropy $H_2$ and let $p_*\in(1/2,1)$ solve $H_2(p)=p\log_2 3$.
Put $t_*=3p_* /(1-p_*)$. Then
$$
 \lim_H\max_{y\ge1} W_H(y,t)^{1/H}=\max(1+t/3,t),
$$
$$
 \lim_H\min_{y\in U_3} W_H(y,t)^{1/H}
   = R(t)=\begin{cases}
      1+t/3 & t\le t_*,\\
      t^{p_*} & t\ge t_* .
   \end{cases}
$$
For each $H$ remove a fraction $O(H^{-1/2})$ of the invertible
classes modulo $3^H$, independently of $t$. Uniformly at every
remaining positive representative, $W_H(y,t)^{1/H}=R(t)+o(1)$.
For every $\epsilon>0$, when sampling starts with probabilities
proportional to the weights, the probability of
$$
 |J_H/H-\min(t/(3+t),p_*)|\ge\epsilon
$$
is at most $2^{-cH}$ for large $H$, with $c=c(t,\epsilon)>0$.
The assertions about the minimum and the remaining classes
include the restriction to first visits from starts in $U_3$.

For $P(w^x)=w^{Tx}$ on the Bergman space of the disk modulo
the span of $1,w,w^2$ the spectral radius is $\sqrt{20/9}$.
Use squared norm $\sum_{x\ge3}|a_x|^2/(x+1)$ on the quotient.

## What it says

L14047 gives the rates for signed roots and concentration at all
roots below weight $3/2$. The estimate here gives one exceptional
set for every weight, including the second transition. The
norm application answers
[Béhani's Question 4.1](https://arxiv.org/abs/2303.03203v1).

For a related weighting, [Skryl, Theorem 2](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md)
fixes the number of inverse gaps and weights their total
length. [Garcia-Labiad, Theorem 1.1](https://doi.org/10.5281/zenodo.25466522)
gives the minimum count at a prescribed total in the
interior range. His section 9 gives the maximum exponent
at fixed odd fraction. For the weighted maximum itself see
[the supplement to post 98](https://rstation.ai/r/collatz/posts/98#comment-DIdqbgRxbx9W5akn),
section B, (1) and (4), under the geometric moment bound.
Here the length is fixed and the odd count varies.

## What it does not give

An exceptional class can contain the same root at many depths.
The typical upper bound alone does not control one specified root.

## Standing

Proved, tier 0. See the [proof](_proof.md) and
`prescribed_histories_maximum_growth`, `ph_typical_weight` and
`ph_bergman` in `paper/parts/p04_backward_tree/prescribed_histories.tex`.

**Dependency roles.** Constant profiles from
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supply the minimum lower bound. The paper derives the geometric
gap estimate it uses for the maximum. The method follows
[Garcia-Labiad, Theorem 1.5](https://doi.org/10.5281/zenodo.24295035)
in the range of success probabilities through $1/3$.

## How to verify

Check the word mass at bias $t/(3+t)$ and the change at $t=3/2$.
Use the mean of the full count for the exceptional classes
without requiring first visits to be periodic in the root.
In the norm identity take an unbounded sequence in a maximizing
class before letting the depth grow.

## Roadmap

The two rates, exceptional set and spectral radius are proved.
