---
name: theory/models_computation/weak_proper_interpretations/L5306_signed_series_concentration_counterexample
desc: "A proper four-dimensional signed series defeats finite-configuration concentration from local word statistics."
tags: []
sources: []
id: L5306
statement: |
  The binary series H(w)=|w|+(#t(w)-#f(w))^2 has an ordinary signed-integer matrix representation of dimension four and satisfies H(w)>=|w|. For every positive integer K there are K+1 sequences of words w_(j,c), 0<=c<=K, of equal lengths N_j tending to infinity, such that every fixed binary window is asymptotically uniform on every interval of length at least epsilon N_j for each epsilon>0, while H(w_(j,c))/N_j=1+c^2. Therefore no assignment of these words to K configurations permits a common positive multiplicative asymptotic value depending only on length and configuration.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5306_signed_series_concentration_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5306_signed_series_concentration_counterexample/_proof|_proof]]: A four-dimensional cancellation series and de Bruijn families refute generic finite-configuration concentration.

***

## Meaning of the counterexample

A finite weighted automaton can retain unbounded cancellation data. Uniform
frequencies of all fixed windows do not by themselves supply a polynomial-scale
value comparison indexed by finitely many configurations. The
[proof](_proof.md) makes both the series and the same-length word families
explicit.

## Standing

Author-recorded, tier 0. H is proper but is not weak for Collatz: 5 -> 8
changes its value from 2 to 12, and 14 -> 7 changes it from 4 to 6.
This is a counterexample to a proposed concentration principle, not a
certificate or a divergent Collatz orbit.

## How to verify

Multiply the displayed four-dimensional matrices and check the exact counts
in the de Bruijn word family. The finite-configuration pigeonhole argument
is independent of how those configurations are assigned.

## Roadmap

No gap remains in the counterexample. A useful concentration replacement
must use additional hypotheses, such as all-context weakness, as the
[[research/models_computation/weak_proper_interpretations/_index|signed-series sketch]]
requires.
