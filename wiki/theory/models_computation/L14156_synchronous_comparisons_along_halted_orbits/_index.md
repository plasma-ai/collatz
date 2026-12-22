---
name: theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits
desc: |
  In any common base a synchronous relation containing all halted
  pairs compares both ways at the first parity change for a positive
  lower density of starts visiting each fixed target prime to three.
  The cycle is in the relation.
tags: []
sources: []
id: L14156
statement: |
  Take T(x)=x/2 for even positive x and (3x+1)/2 for odd positive x.
  Let U_3={y>=1:3 does not divide y}. A halted pair is (x,T^m x)
  with integer m>=1 and T^i x>1 for 0<=i<m. Write hat T(u) for
  T^k u at the least integer k>=1 giving parity opposite to u.
  Fix any integer base b>=2. Suppose R on the positive integers
  contains every halted pair and is recognized by a finite automaton
  reading canonical base-b numerals low digit first, aligning equal
  powers of b and padding only the high end of the shorter word to
  the longer length with zeros or a fixed new symbol. No transitivity
  is assumed. For every y in U_3 let W_y be all odd u in U_3 above y
  such that, for v=hat T(u), both (u,y) and (v,y) are halted pairs
  and R(u,v) and R(v,u) hold. For each such y there is a c>0 with
  #(W_y intersect [1,X])>=cX for all sufficiently large real X.
  Thus R admits an infinite chain x_0 R x_1 R x_2 R ... and is
  not well founded. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14135]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14156_synchronous_comparisons_along_halted_orbits/_proof|_proof]]: Sampling on automatic sets makes each rejected column thin.
Choose a high part outside the finitely many rejection sets,
then prescribe the first odd run and retain visits to the target.

***

**Opposite comparisons occur at the first change of parity on
paths to each prescribed target prime to three.**

## Statement

On the positive integers take $T(x)=x/2$ for even $x$ and
$(3x+1)/2$ for odd $x$. Put $U_3=\{y\ge1:3\nmid y\}$.
A halted pair is $(x,T^m x)$ for some integer $m\ge1$ with
$T^i x>1$ for $0\le i<m$. The endpoint may be one. Write
$\widehat T(u)=T^k u$ for the least $k\ge1$ with $T^k u$ of
opposite parity to $u$.

Fix any integer $b\ge2$. Let $R$ be a relation on positive
integers containing every halted pair. Suppose a finite automaton
recognizes $R$ on canonical base-$b$ numerals, units digit first,
aligning equal powers of $b$. Pad only the high end of the shorter
word to the length of the longer with zeros or a fixed new symbol.
There is no transitivity hypothesis.

For each $y\in U_3$ let $W_y$ consist of the odd $u\in U_3$
with $u>y$ such that, writing $v=\widehat T(u)$,
$$
 (u,y),\ (v,y)\text{ are halted pairs},\qquad R(u,v),\quad R(v,u).
$$
Then $W_y$ has positive lower natural density,
$$
 \liminf_{X\to\infty}\frac{\#(W_y\cap[1,X])}{X}>0 .
$$
Thus $R$ admits an infinite chain $x_0\,R\,x_1\,R\,x_2\cdots$
and is not well founded.

## What it says

The two vertices are distinct. The first comparison follows a
genuine orbit segment. Alignment forces the reverse comparison.
The density is measured among all positive integers.

## What it does not give

The reverse comparison need not be an orbit segment. The density
bound may depend on $y$. The proof does not cover independent
tape speeds or a relation required to contain only single steps.

## What was on file and what is new

[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430]]
gives a cycle through a site prime to three for binary inputs.
Here the cycle has two vertices at a specified parity change,
and the count applies in every common base for each fixed target.

## Standing

Proved at tier 0. This is `theorem_i_no_automatic_well_founded_relation`
(2) in `paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
uses `def_synchronous_automatic` and `automatic_relations_sampling` in
`paper/parts/p06_certificates/automatic_relations.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives a positive natural density of predecessors of each $y\in U_3$.
The upper bound in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with offset zero and shift one controls changes of the predecessor
indicator between consecutive starts.

## How to verify

Check the conversion from visits to halted pairs at targets one
and two. Check why only finitely many sets of high digits can give
rejection. Verify that the chosen odd run ends strictly before
the visit, leaving a positive number of steps to the target.

## Roadmap

The two comparisons and the density bound are proved.
