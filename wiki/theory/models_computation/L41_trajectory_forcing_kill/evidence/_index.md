---
name: theory/models_computation/L41_trajectory_forcing_kill/evidence
desc: |
  Machine checks for L41: segment facts with a mutation control, the
  forced strict-decrease failures on sampled (C1)-(C3) members, the
  (C4) dichotomy on single-rate arctic samples, Lemma-N per-residue
  form detection with the pinned dim-3 witness, and the
  rate-propagation arithmetic. Exact integers, deterministic;
  ~0.1 s --quick, ~0.4 s full.
tags: []
sources: []
created: 2026-07-23T17:10:29Z
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L41_trajectory_forcing_kill/evidence

[[theory/models_computation/L41_trajectory_forcing_kill/_index|..]]

[[theory/models_computation/L41_trajectory_forcing_kill/evidence/main.py|main.py]]: ...

***

Deterministic exact-integer checks of L41: segment facts with a mutation control, forced strict-decrease failures on sampled (C1)-(C3) members, the (C4) dichotomy on single-rate arctic samples, Lemma-N per-residue form detection with the pinned dim-3 witness, and rate-propagation arithmetic. From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L41_trajectory_forcing_kill/evidence/main.py` (about 0.4 s full, about 0.1 s `--quick`); exit 0 = green.
