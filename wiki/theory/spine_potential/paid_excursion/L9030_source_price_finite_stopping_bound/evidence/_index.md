---
name: theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence
desc: "Exact finite tests supporting L9030, with the infinite scope left to its proof."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence

[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|..]]

[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence/main.py|main.py]]: ...

***

The entry point runs the `stopping` section of the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/_index|shared exact evidence]].
It resolves all code and inputs by repository paths, uses integers and
Fractions, and fails on a violated check even under `python -O`.
Full and `--quick` have identical coverage; runtime is a few seconds.
It neither establishes nor excludes an infinite ordinary source, and
it does not certify a uniform arithmetic supplier. The claim's proof
supplies its universal assertions.

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence/main.py`.
