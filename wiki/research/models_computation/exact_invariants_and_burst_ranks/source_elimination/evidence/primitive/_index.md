---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive
desc: "Exact cut and clock obstructions, complete canonical-source census, and guarded paired-packet and primitive fractional word certificates."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:13:59Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py|main.py]]: ...

***

This deterministic author evidence checks the finite clauses used by
[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261's resolved all-clock obstructions]],
[[theory/models_computation/source_elimination/L5262_paired_packet_reset/_index|L5262's paired-packet identity]], and
[[theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_index|L5263's primitive family and complete finite census]].
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|selector argument]]
explains the remaining universal gap and the finite experiments' exact scopes.

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

The full run normally takes seconds to tens of seconds and stays within
1 GiB. It uses Python integers and fractions and the shared tools.Checker.
It resolves every required finite orbit afresh, checks all 401065 smaller
canonical starts for the specified original, and checks the exact three
incoming words and both parameter grids. The only retained inputs are in
assets/cases.json; assets/README.md states their mathematical role.
There is no reduced mode, network dependency or mutable data output.
Failure raises a nonzero exit even under optimized Python.

An odd partial minus-one tail has the canonical fiber asserted only when
its length is positive; the even cut is separate. The minimum incoming
clock is over canonical representatives at one literal target. The negative
fractional all-clock exclusion applies only to equal-length dyadic cuts.
Universal algebraic claims rest on the accompanying written proofs, and
no evidence run grants an independent verification tier.
