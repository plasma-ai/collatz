---
name: theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence
desc: "Exact original-source chain cuts on eleven finite optima, the first-selected failure, and signed native controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:37:16Z
---

# theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence

[[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_index|..]]

[[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence/main.py`.
The entry point runs the `chains` section of the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/_index|shared exact evidence]].
It resolves its inputs relative to retained scripts and uses integers
and Fractions; every failure exits nonzero even under `python -O`.
Full and `--quick` have the same coverage. Runtime is a few seconds.

Every four-aligned selected interval of each of the eleven prescribed
finite optima is checked, including its first relative dip, marker
charge, both boundary Gamma values, original m, and chain membership.
The cases with no bad links exercise the zero-sum exception. The
original11 path11,17,26,13,20 is the explicit first-selected failure.
The reflected cycle5,7,10,5 and a finite native-five path check the
sign and multiplier. Primitive decompositions in the shared test are
additional research controls, not an assumed premise of L9032.

These finite checks confer no independent tier and establish neither
a stronger unweighted bound nor an all-horizon source price. The
adjacent proof supplies the universal statement.
