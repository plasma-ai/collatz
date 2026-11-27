---
name: theory/g0_cycles/L13063_paired_window_graph_nilpotence
desc: "Open uniform nilpotence supplier: every positive walk in the depth-L paired window graph has at most L edges."
tags: []
sources: []
id: L13063
statement: |
  For every integer L>=1, let G_L be the exact paired two-sided
  window graph defined in L13062, whose vertices are 2L block labels
  and whose retained overlapping edges are literal ordinary steps
  between their least CRT representatives. Delete the all-zero base
  vertex. Every directed walk in the resulting graph has at most L
  edges; equivalently its adjacency matrix has (L+1)st power zero.
status: open
depends_on: [L13062]
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T13:05:27Z
---

# theory/g0_cycles/L13063_paired_window_graph_nilpotence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13063_paired_window_graph_nilpotence/_argument|_argument]]: Conditional whole-branch consumer, exact depth-six test, and the unresolved induction on context depth.

***

**Standing.** Open. Exact enumeration proves the proposed bound only
for $1\le L\le6$. No uniform nilpotence, cycle exclusion or verification
tier is claimed.

**Dependency roles.** [[theory/g0_cycles/L13062_paired_window_lift_graphs/_index|L13062
defines the graphs and proves that their uniform acyclicity excludes
exactly the nonbase paired cycle branch]]. The additional bound on finite
walks is stronger than acyclicity; strictness is not established.

The [_argument.md](_argument.md) states the complete conditional consumer,
the finite test and the failed direct inductions. The
[[research/g0_cycles/paired_input_cylinders/window_lifts/_index|window-lift
research account keeps this supplier alongside the ordinary return cover]].

**How to test the recorded finite range.**

```sh
uv run --no-sync python -O wiki/research/g0_cycles/paired_input_cylinders/window_lifts/evidence/main.py
```

The [[research/g0_cycles/paired_input_cylinders/window_lifts/evidence/_index|evidence
account gives the finite domain and exact arithmetic]].

## Roadmap

Prove a depth-uniform rank for returning walks, or refute the proposed
walk bound with a longer positive walk. The induction must retain the
high lift digits and their actual word-dependent forcing: deleting
outer context letters does not preserve an edge.
