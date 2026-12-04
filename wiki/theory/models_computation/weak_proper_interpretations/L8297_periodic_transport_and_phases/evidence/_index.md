---
name: theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/evidence
desc: "Exact integer carries, residue phases, and exhaustive rational cycle means in a specified 729-pair box."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-10-27T23:04:38Z
---

# theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/evidence

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/evidence/main.py|main.py]]: ...

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/evidence/monomial.py|monomial.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository
root. The standard-library entry point checks full integer equalities,
rather than only matching a prefix. It checks the exceptional zero
residue separately, and verifies the modulo-nine phase dimensions.
The weighted-permutation enumeration computes integer multiples of
rational cycle means and checks every member of the finite box.

The universal proofs and the existential stabilization argument are
in the proof page. The finite enumeration tests unclipped linear
radii only; its common expanding rescaling is explicit there.
No optimizer or cached success output is a premise.
