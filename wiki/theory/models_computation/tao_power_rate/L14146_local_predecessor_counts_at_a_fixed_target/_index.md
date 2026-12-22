---
name: theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target
desc: |
  For a fixed positive target prime to three, the predecessor
  count at a prescribed time and odd count has a Gaussian local
  limit in the central window. Its positive coefficient is
  unbounded over targets. Earlier visits are allowed.
tags: []
sources: []
id: L14146
statement: |
  On positive integers let T(2v)=v, T(2v+1)=3v+2. Let J_H(x)
  count the odd T^i x for 0<=i<H. For integers H>=0 and n let
  P_(H,n)(y) consist of all positive x with T^H x=y and
  J_H(x)=n, allowing earlier visits. For each fixed positive
  integer y prime to three there is a real c_y>0 such that for
  every fixed A>0, uniformly in integers H with
  abs(H-2n)<=A sqrt(n) as the integer n tends to infinity,
  #P_(H,n)(y)=(c_y+o(1)) 2^H exp(-(H-2n)^2/(4n))
  / (3^n sqrt(pi n)). The c_y are unbounded above over these y.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_proof|_proof]]: Estimate the discrepancy at odd predecessors on each scale.
Convolve with the fair binomial law and append short paths
to compare the coefficients at different targets.

***

**Fixing the target and the odd count leaves a Gaussian factor
in the number of steps.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers. Write
$J_H(x)$ for the number of odd sites $T^i x$ with $0\le i<H$.
For integers $H\ge0$ and $n$ put
$$
 P_{H,n}(y)=\{x\ge1:T^Hx=y,\ J_H(x)=n\}.
$$
Count every start once, including starts that visited $y$ earlier.

For every fixed positive integer $y$ prime to three there is a
constant $c_y>0$ such that for every fixed $A>0$, as $n\to\infty$
uniformly for $|H-2n|\le A\sqrt n$,
$$
 \#P_{H,n}(y)=(c_y+o(1))\frac{2^H}{3^n\sqrt{\pi n}}
                 \exp\left(-\frac{(H-2n)^2}{4n}\right).
$$
The constants $c_y$ are unbounded above over these targets.

## What it says

The same constant works across every fixed central window at
that target. Both even and odd targets occur.

## What it does not give

The error may depend on $y$. At a periodic target the count
includes paths that have completed laps of the cycle.

## What was on file and what is new

Among the ledger entries for balanced counts, L13784 weights
first arrivals at one by the reciprocal of the start. L14060
restricts the size of the start. Here the count is unweighted
and includes the full range of starts at each pair $(H,n)$.

## Standing

Proved, tier 0. This is `theorem_f_backward_tree`(1) in
`paper/parts/front_matter/introduction.tex`.

**Dependency roles.** The residue estimate in the accompanying
paper bounds the error in the recursion for the two counts.
Its estimate for words with restricted suffixes gives positivity.
The proof below derives the local limit and the unboundedness
from these estimates.

## How to verify

In [[theory/models_computation/tao_power_rate/L14146_local_predecessor_counts_at_a_fixed_target/_proof|the proof]]
check how many visits of one start can fall in one scale interval.
Then check the tail of the binomial convolution and take the
limit with each appended path held fixed.

## Roadmap

The fixed-target assertion is complete.
