---
name: theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence
desc: "Recomputes the product-bound witness, all joint depth pairs in (46,29), the bounded (35,20) path and its components, the (16,10) residue counts, and three control graphs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/_index|..]]

[[theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1112_bounded_survival_counterexamples/evidence/main.py`
from the repository root. The entry point invokes the `suppliers` section
of the phase-sensitive route's checker. The full check is the default;
`--quick` does not reduce this section. The command exits nonzero on any
failed obligation, including under Python optimization.

Recomputes the product-bound witness, all joint depth pairs in (46,29), the bounded (35,20) path and its components, the (16,10) residue counts, and three control graphs.

Universal assertions rest on the displayed proof. These finite author
checks confer no independent verification tier. Required inputs resolve
by repository path; disposable output is not used as evidence.
