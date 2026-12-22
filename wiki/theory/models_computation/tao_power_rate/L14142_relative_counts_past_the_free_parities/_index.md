---
name: theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities
desc: |
  Through (1+b) log_2 X steps for some absolute b>0, both counts
  of starts staying above their initial value, with or without
  equality, agree with the fair ballot prediction to relative
  error smaller than every fixed inverse power of log X.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14142
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers use T(2h)=h, T(2h+1)=3h+2. Let tau(x) be
  the least integer j>=1 with T^j x<x, or infinity if none exists.
  Put lambda=log_3 2. Let q_n be the probability that n independent
  fair bits have at least lambda j ones in every prefix of length
  1<=j<=n, with q_0=1. There is an absolute b>0 such that for every
  A>0, as real X>=2 tends to infinity, uniformly for integers
  0<=n<=(1+b) log_2 X, the number of positive integers x<=X with
  tau(x)>n divided by X is q_n(1+O_A((log_2 X)^(-A))). The same
  formula holds for the count divided by X when T^j x>x is required
  for every integer 1<=j<=n.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_proof|_proof]]: Sum absolute errors over the final count of a biased prefix
and the surviving suffixes. A separation bound turns the
ballot inequalities into both tests on orbit size.

***

**The fair ballot probability predicts both stopping counts
past the number of bits in the starting interval.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
On positive integers use $T(2h)=h$, $T(2h+1)=3h+2$. Define
$\tau(x)=\inf\{j\ge1:T^jx<x\}$ with $\inf\varnothing=\infty$.
For $n$ independent fair bits let $q_n$ be the probability
that every prefix of length $1\le j\le n$ has at least
$\lambda j$ ones, where $\lambda=\log_3 2$. Set $q_0=1$.

There is an absolute $b>0$ such that for every $A>0$, as real
$X\ge2$ tends to infinity, uniformly in integers $0\le n\le(1+b)v$
with $v=\log_2 X$,
$$
 \begin{aligned}
 X^{-1}\#\{1\le x\le X:\tau(x)>n\}
   &=q_n(1+O_A(v^{-A})),\\
 X^{-1}\#\{1\le x\le X:T^jx>x\ (1\le j\le n)\}
   &=q_n(1+O_A(v^{-A})).
 \end{aligned}
$$
The counts are over integers, with times measured in steps of $T$.

## What it says

Even for a growing deadline the error is small compared with
the number predicted to survive. The first count allows returns
to the initial value. The second excludes them.

## What it does not give

The two sets can differ. For example $1$ returns at time two
without ever dropping below its start. The proof supplies no
effective error threshold or conclusion of eventual descent
for every $x>1$.

## What was on file and what is new

[[../library/terras_1976_stopping_time_problem/theorems_1_11_and_1_17|Terras's Theorem 1.11]]
gives $q_n$ for the limiting density of $\tau>n$ at fixed $n$
by taking $k=n+1$. The ledger's ballot estimate L13769(a)
gives the order of $2^n q_n$. Here the deadline can exceed
$\log_2 X$ by a fixed fraction of $\log_2 X$.

## Standing

Proved at tier 0 on the stated input. This is
`theorem_e_long_parity_words` (1) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives both estimates from the profile and ballot bounds
of the accompanying paper.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
is checked at statement level. Its rational case at the three
specified places separates frequencies in `lem_cont_separation`
and bounds the gap between two powers in `lem_stop_size_parity`.
The latter use has dimension two.

## How to verify

Keep the absolute error for every terminal count, including
counts of exponentially small mass. Bound the incomplete block
by the number passing the ballot test in a full block. Compare
the omitted small starts with $Xq_n$.

## Roadmap

Both stopping conventions are covered throughout the stated range.
