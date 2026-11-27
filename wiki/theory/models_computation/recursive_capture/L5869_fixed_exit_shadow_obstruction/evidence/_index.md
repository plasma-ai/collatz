---
name: theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/evidence
desc: "Executable author replays for L5869, with explicit finite domains."
tags: []
sources: []
created: 2026-10-28T11:21:25Z
updated: 2026-10-28T11:21:25Z
---

# theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/evidence

[[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_index|..]]

[[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/evidence/main.py` from the repository root.
This invokes the shared entry point's `fixed_exit` section, normally in seconds.
The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains|domain record]] specifies its exact arithmetic,
inputs, comparisons, native controls and limitations. No optional mode reduces
that section's domain. A failed obligation exits nonzero even under Python -O.

These are author checks; the [[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_proof|written proof]]
supplies the unbounded conclusion. Required fixtures live with the shared owner.
