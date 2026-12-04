---
name: theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/evidence
desc: "Exact invariant residue-span closure with actual numeral witnesses and square-root polynomial checks."
tags: []
sources: []
created: 2026-10-27T21:49:00Z
updated: 2026-10-27T21:49:42Z
---

# theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/evidence

[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
It uses rational arithmetic and the shared evidence harness. Each
residue-span computation starts with the actual leading state, adjoins
digit images only when rank increases, and stops only at invariant
closure. Every basis vector retains its positive-integer witness.
This is an exact reachable-span computation, not a guessed finite
numeral cutoff.

The checker also verifies the finite square-root polynomial, the example
where V2 is proper, and the nonunipotent permutation control. The
spectral-transfer argument and its singular suffix justification are in
the proof. These author checks are not an independent examination.
