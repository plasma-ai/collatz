---
name: theory/models_computation/L9651_q01_component_decomposition/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9651_q01_component_decomposition/_proof

***

## Component decomposition

In the directed graph with edges n->T(n), n in S, every vertex has in-degree
and out-degree at most one. Each component is a directed cycle or a path.
The functions log n, log(n+1), and n give the three balances as sums of
endpoint differences. They telescope on each cycle. Thus a balanced flow
with no cycle is exactly a witness for NC01. A balanced flow with a cycle
already contains a nonterminal positive integer cycle. Conversely every
such cycle is a Q01 flow, and every NC01 witness is a Q01 flow. These two
implications prove the stated equivalence.

The lower bound n>=5 loses no nonterminal cycle: 1 is terminal and
3->5->1, so neither can belong to another cycle. L526 here names the
exclusion statement, not an assumed premise.

## Scope

This decomposition leaves the complete-cycle exclusion intact. It does
not establish strict logical strength of Q01 over L526, since NC01's
truth is unknown. It does not assert that every edge function is a
coboundary. For example, the constant-one edge function has nonzero sum
on the terminal loop; only the three selected endpoint differences
telescope. No universal impossibility of Lyapunov or linear-programming
arguments follows.

The four native control cycles have zero boundary and therefore satisfy
all these balances under their own maps. Actual integer native edges
are used throughout; arbitrary rational endpoints do not supply a Q01
flow. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows|native-flow analysis]]
retains the nonclosed completion problem and its earlier counterexamples.
