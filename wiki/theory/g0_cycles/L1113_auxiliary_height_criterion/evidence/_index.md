---
name: theory/g0_cycles/L1113_auxiliary_height_criterion/evidence
desc: "Checks all 106 retained finite coefficient certificates, symbolic coefficients on the seven-start (46,29) group, the Bezout construction, and six literal sign and multiplier controls."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1113_auxiliary_height_criterion/evidence

[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|..]]

[[theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/main.py`
from the repository root. The entry point invokes the `auxiliary` section
of the phase-sensitive route's checker. The full check is the default;
`--quick` does not reduce this section. The command exits nonzero on any
failed obligation, including under Python optimization.

Checks all 106 retained finite coefficient certificates, symbolic coefficients on the seven-start (46,29) group, the Bezout construction, and six literal sign and multiplier controls.

Universal assertions rest on the displayed proof. These finite author
checks confer no independent verification tier. Required inputs resolve
by repository path; disposable output is not used as evidence.
