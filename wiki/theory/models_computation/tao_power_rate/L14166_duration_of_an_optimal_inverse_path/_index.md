---
name: theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path
desc: |
  Fix a unit target and a number n of odd returns. The unique
  unit source maximizing the correction takes at most 5n/2+6
  shortcut steps. Equality occurs in one target class at each
  even depth from eight onward.
tags: []
sources: []
id: L14166
statement: |
  On positive integers let T(2x)=x and T(2x+1)=3x+2.
  Let U be the positive integers coprime to six. For x in U
  write g(x)=v_2(3x+1), Sx=(3x+1)/2^(g(x)) and
  H_n(x)=sum_(0<=i<n) g(S^i x), with H_0(x)=0.
  For every y in U and integer n>=0, among x in U with
  S^n x=y, allowing earlier visits, the maximum M_n^*(y)
  of Q_n(x)=2^(H_n(x)) y/(3^n x) is attained at a unique
  z_n(y). Then 2 H_n(z_n(y))<=5n+12. Equality holds iff
  n=8+2k for an integer k>=0 and
  2^(5k+3) (736y-67) = -13 * 3^(2k+3) mod 3^(2k+9).
  For each such k this gives exactly one class of unit
  targets modulo 3^(2k+9), starting with 1969 mod 3^9
  at k=0. No fixed y gives equality at two depths.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T05:53:26Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|_proof]]: Track competing unit paths as the depth increases. Equality
forces two fixed lists of gaps separated by zero or more
copies of one pair. A rational cycle reduces optimality for
every repetition count to a finite comparison of six gaps.

***

**For $n$ odd returns to a fixed unit target the unique optimal
unit path takes at most $5n/2+6$ shortcut steps.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $U$ consist of the positive integers coprime to six. For $x\in U$
write $g(x)=\nu_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$$
 H_n(x)=\sum_{i=0}^{n-1}g(S^i x),\qquad
 Q_n(x)=\prod_{i=0}^{n-1}\left(1+\frac{1}{3S^i x}\right)
       =\frac{2^{H_n(x)}S^n x}{3^n x}.
$$
Thus $H_0(x)=0$ and $Q_0(x)=1$. For every $y\in U$ and
integer $n\ge0$, allow earlier visits to $y$ and put
$$
 M_n^*(y)=\max_{x\in U,\ S^n x=y} Q_n(x).
$$
The maximum is attained at a unique source $z_n(y)$. It satisfies
$$
 2H_n(z_n(y))\le 5n+12.
$$
Equality holds exactly when $n=8+2k$ for an integer $k\ge0$ and
$$
 2^{5k+3}(736y-67)\equiv-13\cdot3^{2k+3}\pmod{3^{2k+9}}.
$$
This specifies one class of targets in $U$ modulo $3^{2k+9}$
for each $k$, starting with $1969\bmod 3^9$. No fixed target
attains equality twice.

## What it says

The winner minimizes $x2^{-H_n(x)}$ among unit sources at the
given depth to $y$. Equality at arbitrarily large depths makes the
slope $5/2$ sharp even with an arbitrary fixed additive constant.
At this slope the best additive constant is six.

## What it does not give

The winner need not minimize duration, as in `rank_two_minima`
in the paper. The bound concerns only the maximizing unit source.
Even at depth one, arbitrarily large gaps give unit predecessors
since adding six to a gap preserves the test modulo nine.

## What was on file and what is new

The ledger comparison for inverse maxima and durations gives
L13828 for finite attainment and uniqueness above one and L13830
for the extension to one. The proof of L13889 uses minimum
durations. Here the bound and the equality classes concern the
duration after maximizing the correction.

## Standing

Proved, tier 0. This is part (1) of `theorem_n_inverse_duration`
in `paper/parts/front_matter/introduction.tex`.
`Collatz.Paper.Duration.InverseDuration` is the corresponding
proposition definition. The [proof](_proof.md) derives the bound
and both directions of the equality criterion from the argument
in `paper/parts/p04_backward_tree/inverse_duration.tex`.

**Dependency roles.** The ordering and the comparison of competing
paths are derived here. The finite calculation in
`paper/checks/duration_equality.py` rules out competing initial
segments and verifies the best six remaining gaps in the proposed
class. The earlier claims above give context.

## How to verify

Check the competitor transfers, including decreases in duration,
and trace the steps that lose nothing in the bound. Check the
extra power of three for the unit test at the source. For the
finite comparison run `python3 -I -B paper/checks/duration_equality.py`
from the repository root with Python 3.9 or later and assertions
enabled. The proof gives the reduction to this calculation.

## Roadmap

The bound and the classification of equality are proved.
