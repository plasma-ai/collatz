---
name: theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence
desc: "Exact exponent certificates and finite integer-parity counts supporting the subcritical fresh-side budget."
tags: []
sources: []
created: 2026-10-26T10:34:14Z
updated: 2026-10-26T10:34:14Z
---

# theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence

[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_index|..]]

[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence/main.py
~~~

Both modes check all stated ranges. Dependencies are the Python standard
library and the repository's tools harness; runtime is normally below
a second. Integer and rational arithmetic verify the three exponent
certificates, the exponent margins and moment constants, the endpoint
expansion word counts for lengths 1 through 80, and the full positive
integer parity bijection for lengths 1 through 13. The multiplier-five
count at length 40 checks the failure of the same counting premise.

These checks support the proof's ingredients. They do not replace the
infinite disjointness, partition, or integration arguments.
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/_index|The inverse-clock evidence]]
separately verifies attained side clocks and the complete threshold
distribution test on the transient 27 prefix.
