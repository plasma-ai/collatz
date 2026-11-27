---
name: theory/models_computation/source_elimination/L13039_convex_carry_counterexample/_proof
title: "Convex carry bounds admit nonnative payers: proof"
desc: "At source 41 of original 27 the complete smaller-original bank never visits the cut, while the relaxed carry interval admits the original 1 with unbounded margins."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Convex carry bounds admit nonnative payers: proof

***

[[theory/models_computation/source_elimination/L13039_convex_carry_counterexample/_index|The claim card fixes the exact statement and its dependency roles]].

This is an author-recorded counterexample to replacing exact carry
membership by its extremal interval. It is not a counterexample to
Collatz.

Under the shortcut map T, source 27 has T(27)=41. Follow every smaller
positive original q=1,...,26 to its repeated cycle. Each reaches the
cycle{1,2}. None of these complete paths contains41. Because subsequent
values merely repeat the retained cycle, this excludes every clock,
not just a tested inverse depth. The exact entry point recomputes all
26 paths and their cycles. The first source hit of their full union is
T^59(27)=23.

Use the affordable original q=1, whose b=1,c=1 coordinates give Y=2.
For every integer v>=10, put s=2v and

    B_v=41*4^v-2*3^v.

Then

    2^s*41+3^v-B_v=3^(v+1).

Thus the full ternary divisor and original price in the carry equation
hold. Nevertheless there is no native word from q to41 at any length.

Both interval inequalities hold. The lower margin is

    B_v-(3^v-2^v)=41*4^v-3*3^v+2^v>0.

The upper margin is

    2^v*(3^v-2^v)-B_v
      =4^v*((3/2)^v-42+2*(3/4)^v)>0,

since 3^10>42*2^10 and (3/2)^v is increasing. Both margins tend to
infinity; no bounded rounding margin repairs the implication.

The exact carry criterion then gives B_v not in C_(2v,v) for every
v>=10. As a separate finite implementation check, the entry point
constructs all of C_(20,10) and rejects B_10 explicitly.

The whole-bank exclusion uses one fixed positive original27 and the
fully resolved positive originals below it. No density or formal-word
interpretation is involved. Its later actual merger remains admissible,
so this failure does not bar a source-dependent choice of another cut.
The four nontrivial control cycles are replayed by the same evidence
group; no interval identity is used to infer their termination.
