---
name: theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence
desc: "Reconstructs the r=8 primitive decorated word, all rotations and its exact closed form; checks the global-height obstruction and the word-height two-coordinate repair."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence

[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/_index|..]]

[[theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1114_global_height_auxiliary_obstruction/evidence/main.py`
from the repository root. The entry point invokes the `height_obstruction` section
of the phase-sensitive route's checker. The full check is the default;
`--quick` does not reduce this section. The command exits nonzero on any
failed obligation, including under Python optimization.

Reconstructs the r=8 primitive decorated word, all rotations and its exact closed form; checks the global-height obstruction and the word-height two-coordinate repair.

Universal assertions rest on the displayed proof. These finite author
checks confer no independent verification tier. Required inputs resolve
by repository path; disposable output is not used as evidence.
