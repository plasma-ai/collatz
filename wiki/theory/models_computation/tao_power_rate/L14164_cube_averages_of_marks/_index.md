---
name: theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks
desc: |
  The mean product of a centered mark over the vertices of
  a uniform integer cube in [1,N] tends to zero at every
  fixed order at least two. The increments may have either
  sign and vertices may coincide.
tags: []
sources: []
id: L14164
statement: |
  Use shortcut T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Let f be a fixed bounded real function on the positive
  integers with f(Tx)=f(x) except at finitely many x and
  lim_{X->infinity} (1/X) sum_{1<=x<=X} f(x)=0.
  Fix an integer s>=2. For real N>=1 choose uniformly among
  all ordered integer tuples (x,h_1,...,h_s) such that
  x_A=x+sum_{i in A} h_i belongs to [1,N] for every subset
  A of {1,...,s}, including the empty set. Allow signed and
  zero increments and repeated vertices. The expectation of
  the product of f(x_A) over all subsets A tends to zero
  as N tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T05:54:05Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_proof|_proof]]: Use the last tie of two independent counts to control the
variance added by a leading digit. Transfer this bound to
Fourier bands. A nonzero cube term needs four frequencies
comparable to its largest one.

***

**A mark of mean zero has vanishing average product over
integer cubes of each fixed order at least two.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A mark
is a bounded real function $f$ on these integers with
$f(Tx)=f(x)$ except at finitely many $x$. Fix a mark with
natural mean
$$
 d(f)=\lim_{X\to\infty}\frac1X\sum_{1\le x\le X}f(x)=0
$$
and an integer $s\ge2$. For real $N\ge1$ sample an ordered
tuple $(x,h_1,\ldots,h_s)$ uniformly among the integer tuples
such that
$$
 x_A=x+\sum_{i\in A}h_i\in[1,N]
 \qquad\text{for every }A\subseteq\{1,\ldots,s\}.
$$
In particular $x_\varnothing=x$. The $h_i$ may be positive,
negative or zero. Then
$$
 \lim_{N\to\infty}\mathbb E
       \prod_{A\subseteq\{1,\ldots,s\}} f(x_A)=0 .
$$
Even if vertices coincide, the product has $2^s$ factors.

## What it says

Each tuple has the same weight. The base and its neighbors
bound $|h_i|$ by $\lfloor N\rfloor-1$, and the tuple with
base one and all increments zero always qualifies. In order
two, extending the restricted mark by zero, the unnormalized
sum is the sum over shifts of squared autocorrelations.

## What it does not give

The increments are averaged. The conclusion gives no estimate
at an individual prescribed tuple of increments or for marks
that vary with $N$.

## What was on file and what is new

L14121 assumes the order-three estimate (U) for centered
component indicators. L14122 assumes (V) for a sequence of
functions with small average change under $T$. Here the
estimate is proved for every fixed centered mark and every
fixed order $s\ge2$. The comparison with observables at a
prescribed time is in `paper/parts/front_matter/related_work.tex` under
“Cubes and three translates.”

## Standing

Proved, tier 0. This is Theorem M(1), `theorem_m_three_translates`
in `paper/parts/front_matter/introduction.tex`.
`Collatz.Paper.Translates.CubeAverages` is the corresponding
proposition definition. The [proof](_proof.md) derives the
integer average and the companion estimate on real intervals
from the argument in `paper/parts/p02_two_starts/uniformity.tex`.

**Dependency roles.** The part of Theorem D(1) needed here
is continuity of the limiting variance profile for leading
digits. We use `landing_law` (d) for the two moments and
`lem_erased_last_tie` (1) in
`paper/parts/p02_two_starts/erased_digits.tex` for the loss
of variance. The proof of the full erasure law in L14136
uses the Subspace Theorem. The leading-digit argument here
is independent of that assumption.

## How to verify

Check the direction of the variance loss, including both
endpoint ranks. Check the Fourier bound on the last band of
the grid and the cancellation when only three frequencies are
large. Finally compare the lifted sum with the number of
admissible tuples.

## Roadmap

The average at every fixed order is proved.
