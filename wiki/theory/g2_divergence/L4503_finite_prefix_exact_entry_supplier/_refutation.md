---
name: theory/g2_divergence/L4503_finite_prefix_exact_entry_supplier/_refutation
title: "Finite input data do not supply a smaller ancestor of the entry target \u2014 argument"
desc: "Exact argument and scope of L4503."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Finite input data do not supply a smaller ancestor of the entry target — argument

***

Take $n=3487$. Literal replay gives the initial return depths $5,2,2$,
and the first $B$ target is $7033=(4131n-1213)/2048$.
For every $1\le m\le3486$, the executable evidence follows the entire
orbit until it reaches 1 or a previously certified orbit reaching 1,
and rejects if it visits 7033. It covers all 3486 sources, adds 5506
previously unseen states, and the longest new segment has length 81.
This is a terminating finite calculation with no untested source or
unbounded time assumption. The final cycle is $1,2,1$ and avoids 7033.
Thus no smaller positive integer can be an ancestor of this target,
at any inverse word length, refuting the stated universal assertion.

The recurrence table is recomputed from the literal map by
`evidence/main.py` under the shared research evidence; no saved success
output is consumed. It also checks the input prefix and target exactly.

This refutes removal of the infinite-tail hypothesis from the exact-entry
supplier. It does not refute a supplier conditioned on an infinite
depth-$\{2,3\}$ tail, or one joining a later target in the transformed
orbit. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|The prefix coverage problem]] retains both
possibilities and distinguishes them from this finite counterexample.
