---
name: theory/models_computation/tao_power_rate/L13788_zero_trits
desc: |
  On balanced words a run of high zero trits has at least
  its uniform frequency asymptotically. An escaping orbit
  would force a strict excess at every sufficiently large scale.
tags: []
sources: []
id: L13788
statement: |
  Let r>=1 be an integer and m=9^r. On binary words of length
  2m starting with 1 and having m ones at zero-based positions
  i_1<...<i_m put P=sum_j 3^(m-j) 2^i_j. Let Z_r be 3^(m-r)
  times the fraction for which the least nonnegative residue of
  4^(-m) P modulo 3^m is below 3^r. Then Z_r>=1-O_D(r^(-D))
  for every D>0. If any positive integer orbit is unbounded,
  liminf Z_r>1. Both conclusions also hold replacing 4^(-m) P
  by sum_{i=1}^m 3^(i-1) 2^(-H_i) with H_i the cumulative totals
  of independent positive gaps of masses 2^(-a), and fraction
  by probability. [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13782, L13783, L13785]
created: 2026-12-12T07:40:58Z
updated: 2026-12-12T07:40:58Z
---

# theory/models_computation/tao_power_rate/L13788_zero_trits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13788_zero_trits/_proof|_proof]]: The negative errors from shortening the congruence are
summable. One escaping orbit would contribute an additional
positive term at its first crossing of each large scale.

***

**A single upper bound on the frequency of zero digits would
exclude escape.**

## Statement

Take an integer $r\ge1$ and $m=9^r$. Choose a word uniformly
among the binary words of length $2m$ starting with 1 and
having $m$ ones. With their positions numbered from zero, put
$$
 P=\sum_{j=1}^m3^{m-j}2^{i_j},\quad
 0=i_1<i_2<\cdots<i_m<2m,\qquad
 Z_r=3^{m-r}\Pr\!\left([4^{-m}P]_{3^m}<3^r\right).
$$
Brackets denote the least nonnegative residue. Powers of two
in denominators use modular inverses. For every $D>0$,
$$
 Z_r\ge1-O_D(r^{-D}),\qquad
 \text{any unbounded positive orbit}\quad\Longrightarrow\quad
                      \liminf_{r\to\infty} Z_r>1 .
$$

Both conclusions hold also for independent positive gaps with
probabilities $2^{-a}$ in place of the word. With $H_i$ their
cumulative totals use $\sum_{i=1}^m3^{i-1}2^{-H_i}$ in place
of $4^{-m}P$.

## What it says

The event asks that the highest $m-r$ of the $m$ ternary
digits all be zero. The normalization gives 1 for a uniform
residue. The lower bound holds even for the words with the
number of ones prescribed. If $Z_r\le1+o(1)$ on an unbounded
subsequence in either test, every positive orbit eventually
enters a cycle.

## What it does not give

The upper bound is open. There is no assertion that a strict
excess implies escape. The test leaves open cycles other than
the one through 1.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
bounds a change of the last ternary digit with the total
retained. The comparison here controls the entire negative
part on the positive integers, uniformly over the depth.
This prevents the surplus along a single escaping path
from being offset by losses at other sites.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered ternary prefixes, runs of
zeros, positive lifts and negative parts. The comparison is
confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI.

## How to verify

Check the term at site 1 in the cutoff identity, the length
of a path of good departures, summability after taking the
supremum in depth, the partial last gap at an even target
and the local limit at a fixed visitor to an escaping site.

## Roadmap

- [x] Bound the shortfalls with the total prescribed.
- [x] Detect escape by an excess in one ternary interval.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the frequency from above along a subsequence.
