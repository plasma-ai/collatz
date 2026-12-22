---
name: theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence
desc: |
  Two integer and rational calculations enclose the first two
  rescaled Syracuse masses. Their gap tables and treatments of the
  first omitted edge are different.
tags: []
sources: []
created: 2026-12-21T20:56:03Z
updated: 2026-12-21T20:56:10Z
---

# theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence

[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|..]]

[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/main.py
~~~

Both the default and the quick run perform the complete calculation.
Allow one minute. The programs use Python integers, rational numbers
and the repository checker. They need no external data.

* [Truncated gaps](util/truncated.py) forms every row through depth
  nine using gaps through 48. It counts 324,900 vertices by levels
  and bounds continuations from the first omitted child of each
  sibling list and its next 15 siblings.
* [Binary recurrence](util/binary.py) traverses all units through
  depth eleven with downward rounding. It visits 487,438 vertices
  in depth-first order. A shifted argument accounts for all omitted
  siblings together.

Each calculation bounds the omitted weight, checks the initial
orderings, compares all surviving addresses up to stabilization and
checks the endpoints for both limits and their ratio. The
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|proof]] justifies the reduction to this family,
the error bounds and their use at unbounded depths. These analytic
steps are outside the programs.
