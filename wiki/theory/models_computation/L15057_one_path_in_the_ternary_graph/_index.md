---
name: theory/models_computation/L15057_one_path_in_the_ternary_graph
desc: |
  Inselmann's balanced ternary graph for almost every
  positive real has one path through all rows. Two time
  translations represent the same path.
tags: []
sources: []
id: L15057
statement: |
  For almost every x>0 let row n have values (3/2)^n 3^(-v) x,
  v integral. Retain each whose nearest integer (ties down)
  is prime to three. The successor is in row n+1 with column
  v for odd rounding, v+1 for even. There is exactly one path
  indexed by all integer rows. Its values lie in (3/4,9/4].
  [map: nearest integer real map F]
status: proved
tier: 0
depends_on: [L15055, L15056]
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15057_one_path_in_the_ternary_graph

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15057_one_path_in_the_ternary_graph/_proof|_proof]]: Count the images from an earlier row by adjacent
survivors. A second past would force linear growth.

***

**Almost every graph has one path with an infinite past.**

## Statement

For $x>0$ put $y_{n,v}=(3/2)^n3^{-v}x$ with $n,v\in\Z$.
Retain $(n,v)$ if $3\nmid[y_{n,v}]$, rounding to the nearest
integer with ties down. The successor in row $n+1$ keeps column
$v$ if the rounded value is odd and moves to $v+1$ otherwise.
For Lebesgue almost every $x>0$ there is exactly one sequence
$(v_n)_{n\in\Z}$ of retained vertices following these edges,
with vertex $(n,v_n)$ at index $n$. All its values lie in
$J=(3/4,9/4]$.

## What it says

The value at the successor is $F(y)$ of L15055. The path
uses the one representative in $J$ of each row.

## What it does not give

Allowing the row index to differ from the time by an
arbitrary integer counts every time translation separately.

## What was on file and what is new

The graph is the one in
[[../library/inselmann_2024_real_collatz/conjecture_4_3|Inselmann's Conjecture 4.3]].
The search for balanced ternary graphs in the theory pages
found no proof. Entry alone would allow two paths with
different pasts and the same future.

## Standing

L15055 gives entry for every level almost surely. L15056
bounds the chance that adjacent levels still differ. We
derive the backward counting argument here.

## How to verify

Read `real_history` in `paper/parts/p02_two_starts/pair_law.tex`.
Check that the count of levels with an infinite past in
$[0,N]$ uses at most $N+s+1$ earlier levels.

## Roadmap

This does not classify the exceptional parameters.
