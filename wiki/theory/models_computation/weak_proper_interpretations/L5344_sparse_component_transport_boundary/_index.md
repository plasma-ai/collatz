---
name: theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary
desc: "The cheapest nonkilling component need not govern the actual inverse-source value."
tags: []
sources: []
id: L5344
statement: |
  There are finite, uniformly proper three-state min-plus values whose globally cheapest accessible and coaccessible nonkilling component has rate 1, but specified actual Collatz inverse-source families have value 2|b(n)|. One example selects the component by the first canonical bit; another has W(n)=|b(n)| for even n and 2|b(n)| for odd n, so every positive-depth odd inverse source uses rate 2. Neither example satisfies canonical weakness.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:15:40Z
---

# theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/evidence/_index|evidence/]]: Exact sparse selector values, integral inverse segments, and terminal eligibility tests.

***

## Exact failed inference

Accessibility, coaccessibility, and nonkilling support alone do not transport the globally minimal rate to an actual inverse word. A terminal restriction survives every choice of leading mantissa. These examples do not refute a transport theorem that explicitly uses both weak inequalities.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. No proof of orbit boundedness or refutation of it is claimed.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
