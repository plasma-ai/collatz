---
name: theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms
desc: |
  A bounded number of sizes in an unordered list of
  translated histograms suffice for the parity counts.
tags: []
sources: []
id: L15061
statement: |
  Take n=ceil((1+delta)m) and k>=epsilon m^2.
  Keep the length k+n support from L15060, split by
  the low k bits. Each row counts its distinct points
  by the next m bits. From the unordered histograms
  up to independent translations, the count J_m(t)
  is read by binomial comparison at no more than
  1+1/delta sizes. This works at sufficiently large m
  after eta 2^(k+1)/sqrt(pi k) edits to whole rows if
  2 eta < exp(-(1+delta)^2/epsilon), for fixed positive
  delta and epsilon, at bounded phases. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15059, L15060]
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15061_parity_counts_from_unordered_histograms/_proof|_proof]]: Isolate single counts by the two gaps. Count the mixed
rows at each size and recover the shifts with probes
that change one letter.

***

**The table tolerates changes to entire histograms.**

## Statement

Fix $\delta,\epsilon>0$, $A\ge1$, $\eta\ge0$ with
$2\eta<\exp(-(1+\delta)^2/\epsilon)$. Set
$n=\lceil(1+\delta)m\rceil$, $k\ge\epsilon m^2$,
$H=2^{k+1}/\sqrt{\pi k}$.
Use the support at phase zero, meaning index $i=0$,
in [[theory/models_computation/tao_power_rate/L15060_gaps_between_occupied_residues/_index|L15060]]
at length $k+n$, with any admissible sequence bounded by $A$.
Split residues into rows according to their low $k$ bits.
Count the distinct points in each nonempty row according to
the next $m$ bits. Give each resulting histogram an arbitrary
cyclic shift and retain their multiset. The orientation is kept.

For all sufficiently large $m$ the procedure below recovers
the number $J_m(t)$ of odd departures in $m$ shortcut steps
for each residue $t$ modulo $2^m$. It uses histograms of at
most $1+1/\delta$ specified totals. It works after at most
$\eta H$ arbitrary deletions, insertions or replacements of
whole histograms.

## What it says

The formula uses the frequencies of shapes of a given size.
There is no need to identify an individual original row.

## Standing

Freund's [[../library/freund_2026_ordinary_collatz_trajectories/reconstruction|reconstruction]]
uses $n=4m$ and $k\ge256m^2$. Here we use the gap law
in L15060, comparison modulo eight and successive lifts
of the translation. L15059 bounds the number of extra integer lifts.

## How to verify

Read `word_unordered` in
`paper/parts/p02_two_starts/word_values.tex`.
Check the two shapes modulo eight before recovering shifts.
Insertion and replacement affect each individual frequency
by at most one.

## Roadmap

The estimate is uniform for fixed parameters. It does not
supply an effective threshold for $m$.
