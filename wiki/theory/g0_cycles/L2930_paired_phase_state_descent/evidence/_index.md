---
name: theory/g0_cycles/L2930_paired_phase_state_descent/evidence
desc: "Rebuild the entire finite phase graph, verify every edge, classify fixed maps and reconstruct the mixed-source descent and controls."
tags: []
sources: []
created: 2026-10-27T13:03:44Z
updated: 2026-10-27T13:03:44Z
---

# theory/g0_cycles/L2930_paired_phase_state_descent/evidence

[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|..]]

[[theory/g0_cycles/L2930_paired_phase_state_descent/evidence/graph.py|graph.py]]: ...

[[theory/g0_cycles/L2930_paired_phase_state_descent/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2930_paired_phase_state_descent/evidence/main.py`.
The graph is rebuilt from its declared coefficient bounds and every positive
composition; no cached edge list or discovery output is read. Every affine
identity is independently checked in the original odd-state coordinate.
The mixed-source and rejected-source words are exact inputs in assets/guards.json.
The complete fixed-phase classification and native signed/multiplier controls
are checked separately. These calculations establish the finite graph's
content and the named witnesses, not arbitrary-source coverage.
