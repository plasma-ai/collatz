---
name: theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls
desc: |
  Simple paired walks have a uniform bound on their multiplicative
  correction. Native maximum lengths at depths seven and eight
  equal the depths. Four changes to the translations give acyclic
  graphs with longer walks than the proposed depth bound.
tags: []
sources: []
id: L14468
statement: |
  Use the depth L>=1 graph G_L of L13062 with the all-zero vertex
  deleted. A walk with m edges has a word W of 2L+m labels.
  Both degrees are at most one. For every walk with distinct
  vertices and every 0<=a<=b<=m, put U=W[a:b], H_i=P_(W[i:i+2L]),
  using half-open zero-based slices and the products of L13062.
  Then 3/(4 H_a)<Q_U/P_U<H_b. If B counts labels 2 in W[0:m],
  then m ln(32/27)<2L ln 64+ln(4/3)+B ln(3/2).
  If W has period r<=m, its first r labels have a positive
  integer fixed point. The native maximum walk lengths at
  L=7,8 are 7,8. At L=12,13 simple walks of lengths 11,12 exist.
  Keeping the same moduli and replacing (t_1,t_2) by (1,37),
  (7,31),(1,29),(17,37) at L=2,3,5,5 respectively gives acyclic
  graphs after the deletion with maximum lengths 3,4,6,7.
  [map: paired 3x+1 blocks and stated changes of translation]
status: proved
tier: 0
depends_on:
  - L13062
created: 2026-12-23T04:50:24Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/_proof|_proof]]: Lift the full word to ordinary inputs, sum reciprocal
corrections by size and enumerate candidates for three
edges by splitting the word at a fixed position.

[[theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence/_index|evidence/]]: Exact counts at depths seven and eight, complete graphs
for four altered translations and literal walk witnesses.

***

**At depths seven and eight the longest positive walks have
exactly seven and eight edges. Keeping the multipliers and
changing the translations can violate the proposed length bound
even in an acyclic graph.**

## Statement

For labels $j=0,1,2$ use $F_j(z)=(q_jz+t_j)/p_j$ with
$$
 p=(16,32,64),\quad q=(9,27,81),\quad t=(0,1,5).
$$
Write $F_U=(Q_U z+\tau_U)/P_U$ for chronological composition,
with unreduced products $P_U,Q_U$. Use the depth $L\ge1$ graph of
[[theory/g0_cycles/L13062_paired_window_lift_graphs/_index|L13062]]
after deleting the all-zero vertex. A walk of $m$ edges records
$2L+m$ labels $W$. Use half-open slices beginning at zero.

Both degrees are at most one. If the vertices are distinct,
then for $0\le a\le b\le m$, $U=W[a:b]$, $H_i=P_{W[i:i+2L]}$,
$$
 \frac{3}{4H_a}<\frac{Q_U}{P_U}<H_b.
$$
For $B$ occurrences of label two in $W[0:m]$ this gives
$$
 m\ln(32/27)<2L\ln64+\ln(4/3)+B\ln(3/2).
$$
If the entire word has period $1\le r\le m$, its first $r$
labels have a positive integer fixed point.

Native maximum walk lengths at $L=7,8$ equal $7,8$. Simple
walks of lengths $11,12$ exist at $L=12,13$ respectively.
Changing just the translations $t_1,t_2$ in both the contexts
and the edges gives the following acyclic graphs after deletion.

| $L$ | $t_1$ | $t_2$ | Maximum edges |
| --- | --- | --- | --- |
| 2 | 1 | 37 | 3 |
| 3 | 7 | 31 | 4 |
| 5 | 1 | 29 | 6 |
| 5 | 17 | 37 | 7 |

## What it says

On any simple walk the length is at most linear in the sum of
the depth and the number of expanding labels in the indicated
prefix. The constant in the lower ratio bound accounts for
all additive corrections on that prefix at once. Each changed
pair consists of positive integers prime to six. Thus those
conditions and acyclicity alone cannot imply the bound in
[[theory/g0_cycles/L13063_paired_window_graph_nilpotence/_index|L13063]].

## What it does not give

The simple-walk estimate does not exclude a cycle. The examples
at depths twelve and thirteen give lower bounds only. The
altered translations give no native counterexample.

## What was on file and what is new

The [[theory/g0_cycles/L13063_paired_window_graph_nilpotence/_argument|argument for L13063]]
records the native maxima through six and a failure of projection
to smaller depths. The
[[research/g0_cycles/paired_input_cylinders/window_lifts/_index|window analysis]]
separates individual feasible contexts from actual walks. Here
the finite maxima extend through eight, and the changed maps
give actual acyclic graphs violating the depth bound. The
ratio estimate uses the disjoint input classes to bound all
the reciprocal corrections along one walk.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library cards covered L13063, paired window
and paired-window. The comparison included the paired cylinders
and the failure of depth projection. No literature search was made.

## Standing

Proved at tier 0. Working notes on paired graphs supplied the
degree observation, native maxima, split search and changed
translations. A GPT-6.2-Astra reader of the first notes reported
separate graph counts and the four examples. A separate Gemini 4 Neon
reader checked the larger examples in later working notes.
Independence from the writers and card author is unconfirmed.
The card author derived the walk criteria and reciprocal estimate
and wrote and ran the [checks](evidence/_index.md). Neither
earlier reading covers this version.

**Dependency roles.** Tier 0 L13062 supplies the native input and
image congruences and the positive inverse on the image classes.
The computations for changed translations use the defining
congruences directly.

## How to verify

Check the position of the central edge and the two ends of the
word in the [proof](_proof.md). Compare the short graph counts
with the full edge search for each changed pair. Check the
wraparound in the modular interval search for the native graphs.

## Roadmap

A uniform bound needs to control the native words whose ratios
stay in the permitted interval on every segment and whose
vertices do not repeat. A proof must also exclude nonbase cycles.
