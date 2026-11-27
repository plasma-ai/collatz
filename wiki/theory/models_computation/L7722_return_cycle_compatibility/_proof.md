---
name: theory/models_computation/L7722_return_cycle_compatibility/_proof
title: "Finite opposed-pair tests miss a three-way return cycle: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Finite opposed-pair tests miss a three-way return cycle: proof

***

This is the author-recorded proof of [[theory/models_computation/L7722_return_cycle_compatibility/_index|L7722]].

Use L7721's low-word and positive-top conventions. The witnesses are

| low word | value and width | actual return | top pair |
| --- | --- | --- | --- |
| `11` | 3, 2 | \(7\to11\) | \((1,2)\) |
| `1001010` | 41, 7 | \(297\to^+425\) | \((2,3)\) |
| `0010111` | 116, 7 | \(500\to^+244\) | \((3,1)\) |

The middle path is

```text
297, 446, 223, 335, 503, 755, 1133, 1700, 850, 425.
```

The complete last path is in `return_three_cycle.json`. All three native
paths, endpoints and top pairs are replayed. Merging the three diagonal
states transfers all three comparisons to the prefix `11`, giving
\(R(7,11),R(11,15),R(15,7)\). Their transitive closure is reflexive.
These are patched comparison edges, not a claimed Collatz cycle.

The complete transition table and initial state in
`three_cycle_congruence.json` demonstrate that the merging can occur while
passing the finite pair tests. `pair_constraints.json` stores 37158
inequalities; a word is encoded by \(2^{|w|}+W\). The checker runs the
table on every pair and verifies inequality, then verifies equality on the
three displayed words. It also validates every table target and binary
transition. Thus the counterexample concerns an actual finite right
congruence, not merely a coloring of isolated words.

More generally, for each diagonal state, the union of all return graphs
attached to words in that state must contain no finite directed cycle.
Any such cycle transfers to one prefix and contradicts strictness. For a
well-founded comparison, an infinite patched chain is forbidden as well.
Finite-cycle constraints are necessary repairs; they do not resolve
cross-level transitivity, canonical endings or well-foundedness.

The preserved pair list is a finite diagnostic input. Its separation must
not be described as separation of every possible opposed return. In
particular this example leaves the infinite congruence-construction
problem open.
