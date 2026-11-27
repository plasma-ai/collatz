---
name: research/models_computation/automatic_order_exploration/evidence
title: "Automatic-order first tests"
desc: "Exact DFA comparisons, comb graphs, unbounded-family samples, and four finite-cycle guard controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:08:07Z
---

# Automatic-order first tests

[[research/models_computation/automatic_order_exploration/_index|..]]

[[research/models_computation/automatic_order_exploration/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_exploration/evidence/main.py
```

The check uses exact Python integers, the standard library, and the shared
`tools.Checker` harness. Runtime is under a second on the reference run.
There is no reduced mode, network access, external solver, or generated
input dependency. The same obligations run under `python -O`.

`util/orders.py` defines the automata and finite graph from their transition
rules. It does not enumerate possible order certificates. The four order
DFAs each have 42 reachable states in this deliberately unminimized
presentation. The graph results are:

| Relation | Boundary vertices | Boundary edges | Infinite directed clique |
| --- | ---: | ---: | --- |
| Numerical \(>\) | 35 | 34 | No |
| Numerical \(<\) | 35 | 64 | Yes |
| Lexicographic \((v_2(n+1),n)>\) | 35 | 34 | No |
| Its converse | 35 | 64 | Yes |

These graphs examine the infinite regular relations through finite
reachability, under the author-recorded reduction
[[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451]].
The independent arithmetic comparison checks every pair
\(1\le x,y\le128\), plus invalid numeral encodings. The complete
transition-rule reasoning is in the research page and L5451, rather
than inferred from that bounded comparison.

The other checks cover the odd-run formula for every \(2\le k\le128\),
the expanding same-residue orbit-pair family for \(1\le m\le16\),
\(1\le h\le8\), and \(0\le t\le15\), with every intermediate
odd step checked,
the numerical-order failure \(3\to5\), the valuation-order failure
\(6\to3\), the two-cycle formed by adjoining that edge to the
valuation order, and all four listed control cycles. Finite trie automata
recognize each cycle's edge relation exactly. Their no-clique verdict
is accompanied by a failed transitivity guard and reflexivity in the
transitive closure. These are deliberate negative controls against
using the clique test as an unrestricted termination test.
The singleton loop \(\{(1,1)\}\) supplies the complementary guard
control: it passes transitivity and has no infinite clique, but fails
irreflexivity and repeats forever.

The evidence supplies calibrations and exact failures. It supplies no
all-edge Collatz order, no exhaustive census of automatic orders, and
no independent verification of L5451. The finite-product theorem
[[theory/models_computation/L5450_finite_rectangle_height/_index|L5450]]
is proved in prose and does not rely on this computation.
