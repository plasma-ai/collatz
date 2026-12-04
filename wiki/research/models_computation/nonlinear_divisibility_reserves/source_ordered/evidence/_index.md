---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence
title: "Source-order and merger evidence"
desc: "Exact finite source certificates, affine guards, root coordinates, controls and a complete declared base are rebuilt from original inputs."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# Source-order and merger evidence

[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py` from the repository root.
The default run is complete; it needs the system C compiler for the
declared 2^25 base and uses exact integers throughout. `--quick`
omits only that base and does not warrant the finite-base claim.
Output and the compiled audit binary stay in ignored `output/`.
No optimizer, network source or cached success is an input. The exact
478-source list is in `assets/inputs.json`; the runner also reconstructs
it from the retained packet, older finite inputs and explicit formulas.
All obligations use explicit exceptions and remain active under `-O`.

Infinite conclusions require the written proofs of L12006-L12010.
The evidence gives author checks, not independent verification.
