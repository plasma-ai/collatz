---
name: theory/spine_potential/paid_excursion/L8992_two_thirds_source_height_price
desc: "The original source height to the power two-thirds is too small even before the coefficient dip."
tags: []
sources: []
id: L8992
statement: |
  For every positive shortcut original m and every aligned time
  0<=u<sigma(m), lambda_u/(u+1)<=(m+1)^(2/3).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8992_two_thirds_source_height_price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8992_two_thirds_source_height_price/_refutation|_refutation]]: Refutation of L8992.

***

This cheaper explicit price is distinct from [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|the source-core budget]]
and from [[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|the linear price]]. Its failure refutes neither
of those candidates nor an asymptotic estimate with arbitrary original-source
constants.


## Verification

Author-recorded refutation; no independent verification tier is asserted. Read [the complete argument](_refutation.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
