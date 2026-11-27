---
name: theory/models_computation/source_elimination/L5500_preterminal_phase_merger/evidence
desc: "Exact words, rank arithmetic, the giant-family guard, signed source reassignment and native control cycles for the earlier-phase merger."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5500_preterminal_phase_merger/evidence

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|..]]

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5500_preterminal_phase_merger/evidence/main.py

The checker uses exact Python integers and rational arithmetic. It checks
the defining congruence, each native letter on 32 original lifts, the
affine word maps and the universal rank-inequality constants. It also
checks the compressed giant-family congruences, the signed finite
occupation boundary and four complete native control cycles. No giant
power 2^B is materialized. The run takes a few seconds or less and needs
only the repository environment and inputs written in the entry point.

The written proof supplies the binary-cylinder extension to every
original in the progression. Finite regression cases alone do not do so.
The result has author standing; global coverage and an independent
whole-statement examination are not supplied by this checker.
