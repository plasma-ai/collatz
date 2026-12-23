---
name: theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors
desc: |
  The first descent cone has just one row when the first
  run has length at most 2048 or the normalized cofactor is
  below 2^20. This proves the three-ascent bound on both
  slices. A separate conditional estimate uses four possible
  radical bounds.
tags: []
sources:
  - Y. Bugeaud and M. Laurent, J. Number Theory 61 (1996), Theorem 3.
id: L14472
statement: |
  For integers a,b>=1, e>=2 and positive odd integers r,v
  satisfying 3^(a+1)r+2^(e-1)-1=2^(b+e)v, put
  U=2^(3b)(3^(b+1)v+1)^3/(2^(6a+6)r^10).
  On the union a<=2048 or r/3^v3(r)<2^20, U<=1 and
  r^35<2^(24b-6a-15(e-2)) holds exactly at
  (a,r,b,e,v)=(11,1,5,5,519). The second slice uses
  Bugeaud and Laurent Theorem 3 via L10342.
  For integers c>=1, f>=2 take r instead as the least
  positive residue solving 3^(a+b+2)r+3^(b+1)(2^(e-1)-1)
  +2^(b+e)(2^(f-1)-1)=0 modulo 2^(b+c+e+f).
  On the same union r^2>=(3/2)^(b+c-2a).
  Both cost inequalities hold without the union restriction
  if for one pair (gamma,L) in {(7/6,90),(19/16,33),
  (119/100,26),(1197/1000,7)} all coprime positive integer
  triples A+B=C have C<=2^L rad(ABC)^gamma.
  [map: positive odd 3x+1 ascent runs]
status: proved
tier: 0
depends_on:
  - L10342
created: 2026-12-23T04:47:44Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/_proof|_proof]]: Skip impossible intervals of second run lengths by a persistent
high bit. Compare sorted signed exponents modulo 2^128 and use
a two-logarithm estimate for the tail. Eliminate the second run
under a separate radical inequality.

[[theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/evidence/_index|evidence/]]: Check first run intervals, signed exponents modulo 2^128
and the constants for the tail and conditional comparisons.

***

**The nonlinear cost is at most one for every first run of
length at most $2048$, and at every length when the cofactor
after removing powers of three is below $2^{20}$.**

## Statement

Take integers $a,b\ge1$, $e\ge2$ and positive odd $r,v$ with
$$
 3^{a+1}r+2^{e-1}-1=2^{b+e}v,\qquad
 U=\frac{2^{3b}(3^{b+1}v+1)^3}{2^{6a+6}r^{10}}.
$$
Assume $a\le2048$ or $r/3^{v_3(r)}<2^{20}$, with $v_3$
the exponent of three. Then $U\le1$, and the strict cone
$r^{35}<2^{24b-6a-15(e-2)}$ contains exactly the row
$(a,r,b,e,v)=(11,1,5,5,519)$ in this union.

For integers $c\ge1,f\ge2$ take $r$ to be the least positive
solution of
$$
 3^{a+b+2}r+3^{b+1}(2^{e-1}-1)+2^{b+e}(2^{f-1}-1)
 \equiv0\pmod{2^{b+c+e+f}}.
$$
Under the same restriction on $a,r$ one has
$r^2\ge(3/2)^{b+c-2a}$.

A separate conditional conclusion removes the restriction
for both cost inequalities. It suffices that for one pair
$$
 (\gamma,L)\in\{(7/6,90),(19/16,33),(119/100,26),(1197/1000,7)\}
$$
every coprime positive integer triple $A+B=C$ satisfies
$C\le2^L\operatorname{rad}(ABC)^\gamma$, where the radical
is the product of distinct prime factors.

## What it says

A failure of either inequality requires $a\ge2049$ and
$r/3^{v_3(r)}\ge1048577$. The first run bound allows all
descent exponents and cofactors. The other bound allows
arbitrary powers of three in the cofactor.

## What it does not give

The uniform estimates of
[[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|L10343]]
and [[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|L10318]]
remain open. No radical bound with the listed constants is
proved here. The coefficient threshold in the proof concerns
only the displayed elimination.

## What was on file and what is new

L10342 covers $a\le256$ or normalized cofactor at most $4095$.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/_index|digit test]]
extends to $a=2500$ with $e\le48$. Here the first slice
has no such restriction. L10347 gives a conditional tail
at exponent $7/6$. The proof below combines both slices
with a variable exponent and uses the residual lower bound
on $\log_2 r$ as well as that on $a$.

**The search behind "new".** On 2026-12-23 the ledger,
first residue research, digit bounds and L10318, L10342,
L10343 and L10347 were checked for the strict cone, normalized
cofactor, first descent cost and conditional tail. L13681
uses provisional inputs for a different conditional range.
This is a corpus comparison. No literature search was made.

## Standing

Proved at tier 0 under the inputs stated. Working notes
on the first descent supplied the two cutoffs and the
variable exponent argument. A GPT-6.2 Astra reader separately
checked those notes by skipping intervals and computing
signed logarithms. Independence from the original writers
is unknown. The card author derived the reductions, the
sorted exponent comparison and the four budgets, and
ran both modes of the new checks. The earlier reading did
not cover this version.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L10342_first_descent_cost_slices/_index|L10342]]
supplies the cone, the terminal implication and the large
$a$ bound. Only the last uses
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud and Laurent, Theorem 3]],
whose primary statement is checked and used as published.
L10342 specializes it at two for $3$ paired with $1/r$
or $-(2^{e-1}-1)/r$ after normalization. The published
proof is taken as an input.

## How to verify

The [proof](_proof.md) separates the two finite ranges,
the tail, normalization and the conditional elimination.
The [exact checks](evidence/_index.md) reproduce the candidate
rows, the smallest positive exponent difference and the
four coefficient comparisons.

## Roadmap

The open range allows both $a$ and the normalized cofactor
to grow. The cone can become strict when a factor of three
moves into the first run, so induction by this operation
alone does not extend the classification.
