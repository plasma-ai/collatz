---
name: theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals
desc: |
  A lower bound for first arrivals with prescribed time and
  odd count holds uniformly over all positive targets prime
  to three in the central window. Each counted path satisfies
  a strict height bound at every earlier step.
tags: []
sources: []
id: L14147
statement: |
  On positive integers let T(2v)=v, T(2v+1)=3v+2 and let
  J_H(x) count the odd T^i x for 0<=i<H. For every A>0
  there exist c>0 and an integer n_0>=1 such that for all
  integers n>=n_0 and H>=0 with abs(H-2n)<=A sqrt(n), and
  every positive integer y prime to three, at least
  c 2^H/(3^n sqrt(n)) distinct positive integers x satisfy
  T^H x=y, J_H(x)=n and T^i x>2^((H-i)/16)y for every
  0<=i<H. They first visit y at time H. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_proof|_proof]]: Count words with bounded odd counts in every suffix at a
suitable predecessor. The final path from that predecessor
enforces the strict height bound.

***

**A common lower bound counts first visits at a prescribed
time and odd count, even when the target varies.**

## Statement

Let $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let
$J_H(x)$ count the odd sites among $T^i x$ for $0\le i<H$.
For every $A>0$ there are $c>0$ and an integer $n_0\ge1$
such that for all integers $n\ge n_0$ and $H\ge0$ with
$|H-2n|\le A\sqrt n$, and every positive integer $y$ prime
to three, at least
$$
                     c\,\frac{2^H}{3^n\sqrt n}
$$
distinct positive integers $x$ satisfy
$$
 T^Hx=y,\qquad J_H(x)=n,\qquad
 T^ix>2^{(H-i)/16}y\quad(0\le i<H).
$$
Each such $x$ first visits $y$ at time $H$.

## What it says

The same $c$ and $n_0$ work for all targets, including even
targets and sites on cycles. The inequality at time zero
also bounds the starting height from below.

## What it does not give

There is no matching upper bound here. The comparison of
$2^{i/16}T^ix$ with its value at $H$ concerns earlier times
only. It gives no minimum over the entire orbit.

## What was on file and what is new

The ledger's L13848 gives an exponential rate for a minimum
over odd targets prime to three with exponent $1/128$ in the
height test. This bound retains the factor $1/\sqrt n$ in the
central window and uses exponent $1/16$.

## Standing

Proved, tier 0. This is `theorem_f_backward_tree`(2) in
`paper/parts/front_matter/introduction.tex`.

**Dependency roles.** The guarded count in the accompanying
paper is uniform in the target on one ternary class. The proof
derives the bound at every target by adding a bounded number
of steps. It uses no fixed-target asymptotic.

## How to verify

In [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_proof|the proof]]
check the change in both counts when the last steps are
appended. Test suffixes shorter than the added path separately
from those containing it.

## Roadmap

The uniform lower bound is complete.
