---
name: theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence
desc: "A fresh exact rational first-hit-tree sum and an analytic all-integer tail certify the relaxed ternary bound."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:59:57Z
---

# theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_index|..]]

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence/main.py`.
The entry point gives the range, dependencies and failure conditions.
`util/tree_budget.py` derives membership by exact trajectories with
cycle detection, without an imported cycle table. It checks the
pointwise tail inequality and accumulates rational weights.

The multiplier-five check is only its first side generation,
`35296/209715`. It does not certify a summable total budget there;
the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/relaxed_scope|scope analysis]]
states that missing tail separately.
