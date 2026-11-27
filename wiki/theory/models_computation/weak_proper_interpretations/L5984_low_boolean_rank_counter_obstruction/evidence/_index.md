---
name: theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence
desc: "Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded."
tags: []
sources: []
created: 2026-10-27T11:55:11Z
updated: 2026-10-27T12:00:59Z
---

# theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence/main.py|main.py]]: ...

***

## Reproduction and scope

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/evidence/main.py`.
The same command with `python -O` runs every obligation with optimization;
no theorem check uses a bare assert. Python and the repository's shared
Checker are required. Default execution is the full stated finite check,
run sequentially. Allow several minutes on a slow machine.

Sixteen deterministic rank-three support profiles and integer weight
assignments are tested on every binary word through length seven. Checks
cover restricted reset spreads, reset/suffix two-level approximations,
one-sided comparisons, first/last reset envelope bounds and floor
supersolutions. The universal result is the prose proof, not this sample.

The entry point creates a fresh temporary directory under ignored
`evidence/output/`, or the explicit `--outdir`, for every run. Helpers are
sequenced so a downstream check reads newly recomputed data. Every failed
obligation propagates a nonzero exit. Success does not award independent
verification or prove the infinite argument.
