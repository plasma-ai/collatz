---
name: theory/g0_cycles/L13063_paired_window_graph_nilpotence/_argument
desc: "Conditional whole-branch consumer, exact depth-six test, and the unresolved induction on context depth."
tags: []
sources: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T12:55:00Z
---

# theory/g0_cycles/L13063_paired_window_graph_nilpotence/_argument

This is an argument toward [L13063](_index.md), not a proof of it.

If the proposed walk bound holds for every $L$, no positive $G_L$
can contain a directed cycle: repetition would give arbitrarily long
walks. L13062 then excludes every nonbase ordinary paired cycle.
This consumer needs no bound on its period, minimum, or oscillation.
It preserves a denominator-one zero return as an actual graph cycle.

## Exact first test

All candidate edges were enumerated for each depth shown. Indegree
pruning leaves only the base loop; dynamic programming on the remaining
acyclic graph gives the longest positive path.

| L | Vertices | Positive edges | Longest positive path |
| --- | ---: | ---: | ---: |
| 1 | 9 | 0 | 0 |
| 2 | 81 | 9 | 2 |
| 3 | 729 | 59 | 2 |
| 4 | 6561 | 549 | 4 |
| 5 | 59049 | 4605 | 5 |
| 6 | 531441 | 40821 | 6 |

The last row inspects all 1594323 length-thirteen contexts. These
are finite author-recorded facts. They neither prove a bound at a
later depth nor imply that a depth-uniform rank exists.

## What the direct inductions lose

Write $X_i=r_i+h_i n_i$ as in L13062. The exact lifted recurrence is

$$p_{i+L}n_{i+1}=q_{i-L}n_i-k_i,\qquad
-q_{i-L}\le k_i<p_{i+L}.$$

The forcing $k_i$ is determined by the overlapping word, and the
whole conductor is unchanged. Three shortcuts fail:

- On word 121 at depth one, replacing the actual forcings
  $(-5,15,-32)$ by arbitrary members of their ranges permits
  $(-10,-5,17)$ and the spurious positive integer lift cycle
  $(2,1,1)$. Its conductor is $6487>0$.
- The depth-two context 00020 has a zero-defect ordinary edge
  $3888\to2187$. Removing its two outer symbols gives context 002,
  whose least representatives are 0 and 459 and whose defect is 51.
  Thus ordinary edges do not project to ordinary edges at smaller depth.
- The fixed all-two context at depth one has $r=3659$, $h=5184$,
  $k=-12$, and lift map $64n'=81n+12$. The native lift edge
  $52\to66$ increases within the same context, corresponding to
  $273227\to345803$. A rank increasing with lift height in that
  context cannot decrease on every edge.

These are scoped counterexamples, not a prohibition on a return-dependent
rank, valuations, or a cycle-specific use of the exact signed forcing.
The missing step is a uniform induction controlling the high lift digits
when the two outer context symbols are added. No such induction is
proved here.

Long ordinary windows at growing height do not refute the proposed
bound without meeting its additional least-representative condition
at every selected middle state. Likewise separate integer windows
with nonzero gluing defects are not walks in $G_L$.
