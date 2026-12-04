---
name: theory/models_computation/source_elimination/L10000_center_family_shadow_bound/evidence
desc: "Exact valuation identity, resonant lifts, cycle words and Yu's constant with rational bounds."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10000_center_family_shadow_bound/evidence

[[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_index|..]]

[[theory/models_computation/source_elimination/L10000_center_family_shadow_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10000_center_family_shadow_bound/evidence/main.py

The entry point checks the valuation formula exhaustively for A=2..2999
and k=4..39, the native cycle word of P/Q-10 for k=4..40, the fifty
binary lifts and their minimum, the order of3 modulo2^64, and every
numerical inequality of the Yu specialization with rational upper and
lower bounds for e, log2, log3 and log6. All arithmetic is exact. The
checks supplement the proof and award no independent verification.
Dependencies are the standard library and the repository tools package.
Expected runtime is under ten seconds. All checks remain active under
`python -O` and a failure exits nonzero.
