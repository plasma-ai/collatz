---
name: theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_proof
desc: "Proof of L6006: Start 27 excludes both a universal equal-time equal-count predecessor rule and a universal strictly-before-descent join rule."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_proof

***

The exact evidence follows every positive start through 27 until
its first repeat. This determines its entire set of forward values.
The orbit of 27 first meets the union of the smaller forward orbits
at value 23 and time 59; 15 reaches 23 in one step. The same replay
shows every earlier state of 27 is at least 27, and its time-59 state
is below 27.

To check the equal-time equal-count assertion for all horizons,
replay starts 1 through 27 through time 100, retaining both state
and cumulative odd count. No smaller start has the same pair as 27.
All have entered {1,2} by time 100. If a pair has equal phase there,
the nonzero odd-count difference remains constant thereafter. If its
phases are opposite, its states are never equal thereafter. This
proves the infinite assertion from a finite prefix and a proved tail,
not from the absence of a join in a merely bounded search.

A carry replacement B'=B+3^a*q at fixed length t and odd count a
would give the same endpoint from the positive start m-q, whenever
0<q<m and B' is a genuine word carry. The first clause refutes a
theorem demanding such a replacement eventually for every m>1.
It does not refute a condition restricted to hypothetical infinite
survivors, since 27 descends.

Allowing both time and odd count to change avoids the first clause,
but the second forbids requiring the join before descent on every
start. The unrestricted existence of a smaller positive source join
for every m>1 is equivalent to convergence by strong induction, and
is not supplied by this finite certificate.

For controls, the complete forward states of 1,...,4 do not meet the
orbit of 5 for either 3x-1 or 5x+1. In each case 5 reaches or lies on
a nontrivial positive cycle. The evidence checks those failures and
the positive joins from 27 to 31,47,251 in 3,4,27 steps. Guard
exhaustion is an error in every complete-orbit check.
