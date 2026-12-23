---
name: theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent
desc: |
  The shortcut time of a first relative descent determines
  the ordinary time exactly. Both clocks have the same
  strict record holders.
tags: []
sources:
  - "S. Eliahou, J. Fromentin and R. Simonetto, Is the Syracuse falling time bounded by 12? (2021), section 1"
id: L14180
statement: |
  Take positive integer x, real 0<c<=1 and use T(2v)=v,
  T(2v+1)=3v+2. Let L be the first positive time below
  c x under T and G the corresponding time under the
  ordinary map with odd rule 3x+1. One may also use at or
  below in both definitions. Infinite dates agree. At finite
  L the number J of odd departures equals floor(L log_3 2
  + log_3 c) and G=L+J. For strict descent at c=1 both maps
  give the same strict records over starts x>=2. [map: shortcut T and ordinary Collatz]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T19:48:51Z
updated: 2026-12-22T19:54:38Z
---

# theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent/_proof|_proof]]: Bracket the endpoint between half the threshold and the
threshold. The product at distinct departures makes the
interval for the odd count shorter than one.

***

**At the first crossing of a fixed fraction of the start,
knowing the shortcut date determines the ordinary date.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
The ordinary map halves even inputs and sends odd $v$ to
$3v+1$. For fixed $0<c\le1$ let $L$ and $G$ be the first
positive times below $cx$ from $x$ for the shortcut and
ordinary maps respectively, or infinity if none. One can
also use the weak threshold in both definitions. With
$\lambda=\log_3 2$, either both are infinite or the count
$J$ of odd shortcut departures before time $L$ satisfies
$$
 J=\lfloor\lambda L+\log_3 c\rfloor,\qquad
 G=L+J .
$$
At $c=1$ the strict records for the first descent among
starts $x\ge2$ coincide. For both comparisons and integer
$m\ge0$ at $c=1$,
$$
 G>m\quad\Longleftrightarrow\quad
 L>\lfloor(m+1)/(1+\lambda)\rfloor.
$$

## What it says

The ordinary first descent time is sometimes called the glide.
The record prediction occurs in
[Eliahou, Fromentin and Simonetto, section 1](https://arxiv.org/abs/2107.11160v4).
The floor identity also transfers survival counts at a given
deadline between the two clocks.

## What it does not give

The first descent might never occur. The formula at that
date does not exclude a previous date with multiplier below
one and actual value still above the threshold.

## Standing

Proved, tier 0. See the [proof](_proof.md) and
`stop_ordinary_clock` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.
This uses the computer-assisted product estimate of
`conditional_product_bound` in the accompanying paper.

## How to verify

At the repository root run `python3 -IB paper/checks/elementary_checks.py`
for the sparse counts and `python3 -IB paper/checks/half_arc.py`
for the product bound. Check its use only at distinct
odd departures greater than one. Treat the weak return from
one directly. Inverting the floor at $c=1$ uses irrationality.

## Roadmap

The two clock formulas and the record identity are proved.
