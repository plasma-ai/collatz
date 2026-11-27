---
name: research/basin_section_rigidity/evidence
desc: Reproducible finite section normalization, Boolean-model, control-basin, and pair-descent witnesses with no guessed basin labels.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# research/basin_section_rigidity/evidence

[[research/basin_section_rigidity/_index|..]]

[[research/basin_section_rigidity/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/basin_section_rigidity/evidence/main.py

The driver uses exact integer arithmetic. It normalizes all 155 nonempty
joint section words through depth three; checks the explicit Boolean
model on indices 1 through 64; recomputes all twenty control witnesses
from complete finite trajectories; checks the four non-descending control
pairs, the discordant descending pair $(6,7)$, and the exact pair
certificates at 3 and 27; and tests the long-odd-run formulas through
horizon 20. A capped or oversized unresolved trajectory raises an error.
Required inputs are explicit in the driver, and no cached result is read.

The [[research/basin_section_rigidity/_index|research sketch]] states what
each check decides. None proves infinite-dimensionality, global closure,
or universal descent. The separate
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/evidence/_index|guarded
descent evidence]] checks the return maps and valuation barrier instances.
The infinite statements rely on their written proofs. These are author
checks and confer no independent tier.
