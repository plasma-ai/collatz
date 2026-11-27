---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/hard_fixtures
title: Growing-span tests and the missing square input
desc: |
  Exact finite stress tests distinguish failures of particular occurrence premises from full primitive-supplier barriers.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Growing-span tests and the missing square input

***

The `evidence/` paths below are relative to this research folder.

Use [[theory/g2_divergence/L4003_distinct_tail_three_content_bound/_index|the distinct-tail tape]] for the linear-depth test.

`evidence/util/growing_span_probe.py` checks 72 full primitive forms with start
j=8,12,...,100 and spans floor(sqrt(j)), floor(j/2), j. Each first
mismatch is computed from the actual common formal tape and its nonzero
valuation is checked at the same seed cylinder. The maximum primitive
surplus upper bound is 5; the largest content coprime to three is 43.
At j=100,k=100 the surplus is in (-143,-142]. This tests the growing-span repair without extrapolating a finite maximum to infinity.

## The slow de Bruijn selector

The next test replaces the digit-sum order inside each constant-depth
interval by a prefix of a binary de Bruijn cycle. At level m, take
N=2m+1 and R=max(1,ceil(log2 N)); use the first N letters of a cycle
of order R. Such a cycle exists by an Euler tour of the directed binary
overlap graph: every vertex has two incoming and two outgoing edges,
and the graph is strongly connected by successively appending any target
vertex's letters. Each edge represents one R-letter word and is used
once. The script constructs the tour and checks every cyclic R-letter
window. Thus the N-letter prefix has no repeated R-letter subword.

In particular it has no square with stage-period length k>=R. This
removes the precise k=m/2 repetition used in [[theory/g2_divergence/L4004_slow_thue_morse_primitive_supply/_index|the Thue-Morse precision argument]] for all sufficiently
large m. It does not remove every content mechanism. The same stage
multipliers, H2 anchors, DIV* property, and unique formal seed persist.

The first test retains 64 full primitive forms at levels m=8,16,24,32,
with several starts and spans 1, floor(m/4), floor(m/2), m. The maximum
score upper bounds at these levels are respectively 521,203,137,-1901.
Some large finite content survives even without long squares. No
asymptotic bound on the whole primitive family follows from these data.
The exact remaining input for the repeated-block repair is the existence
of long squares; it is false for this explicit selector. Any replacement
must account for its remaining algebraic and numerical content.

It is not a positive integer orbit and not an arbitrary-selector theorem.
