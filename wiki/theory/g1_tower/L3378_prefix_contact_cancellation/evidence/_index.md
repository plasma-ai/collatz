---
name: theory/g1_tower/L3378_prefix_contact_cancellation/evidence
desc: "Exact author checks of the complete packet kernel, odd index, explicit lift and weighted cost in three controls."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:37:10Z
---

# theory/g1_tower/L3378_prefix_contact_cancellation/evidence

[[theory/g1_tower/L3378_prefix_contact_cancellation/_index|..]]

[[theory/g1_tower/L3378_prefix_contact_cancellation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3378_prefix_contact_cancellation/evidence/main.py`.
This forwards to the `packets` suite of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/evidence/_index|shared exact source evidence]],
whose page gives dependencies, parameters and limitations.
It checks 44 cases using complete integer kernels independently
computed by lattice transformations and Smith/Hermite arithmetic.
Expected runtime is under a minute on a typical development machine;
`python -O` retains every obligation. All logarithms are diagnostics.

These finite checks support the displayed identities, not an
extrapolation to all orders. The all-order justification is the
[[theory/g1_tower/L3378_prefix_contact_cancellation/_proof|written proof]].
No independent review or H1 realization is asserted.
