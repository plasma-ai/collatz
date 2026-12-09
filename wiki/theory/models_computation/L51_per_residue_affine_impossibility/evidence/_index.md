---
name: theory/models_computation/L51_per_residue_affine_impossibility/evidence
desc: |
  Machine checks for L51: chain-family and flood-group arithmetic
  (the Step 3 and Step 4 objects, exactly as the proof uses them),
  the corollary (K1) instance grid UNSAT with independently
  verified Farkas duals on both D and the L42 mirror, and mutation
  controls (a halving-only system is SAT with a verified witness;
  a corrupted dual is rejected). Exact rational arithmetic,
  deterministic; ~0.1 s --quick, ~2 s full.
tags: []
sources: []
created: 2026-07-23T17:31:34Z
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L51_per_residue_affine_impossibility/evidence

[[theory/models_computation/L51_per_residue_affine_impossibility/_index|..]]

[[theory/models_computation/L51_per_residue_affine_impossibility/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L51_per_residue_affine_impossibility/evidence/main.py` (or `--quick`). Every check is
corroboration of proof objects or corollary instances; the proof on
the claim page is self-contained and consumes none of this.
