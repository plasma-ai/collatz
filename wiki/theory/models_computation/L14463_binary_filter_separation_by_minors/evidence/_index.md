---
name: theory/models_computation/L14463_binary_filter_separation_by_minors/evidence
desc: |
  Integer comparisons check the root bounds, the two
  endpoints for each determinant estimate and the constants
  for all large degrees.
tags: []
sources: []
created: 2026-12-23T04:45:39Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14463_binary_filter_separation_by_minors/evidence

[[theory/models_computation/L14463_binary_filter_separation_by_minors/_index|..]]

[[theory/models_computation/L14463_binary_filter_separation_by_minors/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14463_binary_filter_separation_by_minors/evidence/main.py
~~~

Both modes take a few seconds. The optional `--quick` flag
runs the same integer and rational tests using the standard
library and repository checker.

The [proof](../_proof.md) reduces the finite table to
powers at the endpoints of intervals. The program checks
the three radius choices, each endpoint including the
overlap at $18000$, the unit coefficient comparison and
the power bounds used for large degrees. It does not test
individual words. The determinant and concavity arguments
are on paper.
