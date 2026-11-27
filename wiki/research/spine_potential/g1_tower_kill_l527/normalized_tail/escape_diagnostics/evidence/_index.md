---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/evidence
desc: |
  Reconstruct actual coefficient matrices, closure lattices and exact
  primitive reset and scalar forms; all failure claims retain finite scope.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/evidence/main.py
```

The driver uses python-flint, exact assignment algorithms, and the
shared Checker. It reads no cached coefficient tables. Inputs come
from the retained L3000 and L3284 constructors. Default coverage is
the seven coefficient orders 7,...,49, operator orders 7 and 14,
reset indices 7,14,28,56 in degrees one and two, scalar degrees
14,28,56 for multiplier three and degree 14 for multiplier five.
All primitive values are checked nonzero at sufficient precision.
The full run takes several minutes or longer, dominated by exact
coefficient construction. `--quick` retains the tied-minimum case
n=21, both operator orders and controls, but shortens the larger grids.

The checks certify finite examples and their exact scope. Neither
LLL optimality, an infinite integer realization, nor a universal
obstruction to stronger height or content estimates is asserted.
The elementary asymptotic arguments are given in the owning page.
