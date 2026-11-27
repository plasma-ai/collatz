---
name: theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence
desc: "Rational logarithm intervals, continued-fraction coverage, exact finite height comparisons, small ordinary descents, and supplemental rational profile controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence

[[theory/g0_cycles/L2467_two_edit_cycle_isolation/_index|..]]

[[theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence/main.py
```

Rational logarithm intervals, continued-fraction coverage, exact finite height comparisons, small ordinary descents, and supplemental rational profile controls. Default and `--quick` have the same declared scope. All decisions
use exact integers or rational numbers; checks remain active under Python
optimization. Dependencies are the repository Python environment and its
shared `tools` harness; expected runtime is less than a minute, with a
one-GiB memory ceiling sufficient for these declared domains. The entry point exits nonzero on a failed obligation and
uses the shared `Checker` protocol. It regenerates reports under ignored
`evidence/output/`; cached success files are never premises.

This is author evidence for the [owning claim](../_index.md), not an
independent examination or a verification tier promotion. Infinite
conclusions use the analytic proof and the exact certificate meanings,
not extrapolation from a finite range.
