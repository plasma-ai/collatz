---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation
title: "Exact propagation, rank and gluing evidence"
desc: "Replayable native source witnesses, primitive carry costs, rank controls and full gluing content."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Exact propagation, rank and gluing evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/main.py|main.py]]: ...

***

This owner checks finite witnesses for signed propagation, primitive carries,
repeated-window source payment, rational affine rank and source-line gluing.
It replays the four existing complete original sources, including every
literal guard and companion. No new native census is used.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/main.py
```

Both normal and quick modes run the complete finite domain. Arithmetic is exact
integer and rational arithmetic using the declared Python environment and
python-flint. The shared Checker remains active under python -O. A run normally
takes a few seconds. Failed obligations exit nonzero. Disposable results are
written only under ignored output/.

## Required inputs and scope

The adjacent assets/witnesses.json retains complete annihilator basis vectors,
three short gluing seeds for each native original, and the exact displayed
costs. Full-lattice equality is verified by canonical HNF; no new LLL discovery
is required. The original-source certificates remain in the sibling
windows/assets/actual_sources.json, and the binary generators and literal
decoder remain in windows/util and arithmetic/util. These are ordinary corpus
inputs, not private session artifacts. Generated outputs are not evidence.

The prime-89 cyclic word and two-clock recurrence examples are binary algebra
controls, not additional native sources. The same-constant enlarged-alphabet
control uses its own full digit-height cap. Its zero form does not refute a
binary source-line theorem. No successful finite test proves the all-height
detector rate or the full positive occupation estimate.

## Mathematical owners

[[theory/models_computation/sparse_transport/L8082_signed_window_propagation/_index|L8082 states signed window propagation and finite-height stopping]].

[[theory/models_computation/sparse_transport/L8083_primitive_zero_carry_cost/_index|L8083 states primitive source-line lower bounds and carry growth]].

[[theory/models_computation/sparse_transport/L8084_repeated_window_source_budget/_index|L8084 states repeated binary windows pay the original source height]].

[[theory/models_computation/sparse_transport/L8085_rational_affine_rank_bound/_index|L8085 states quadratic rational affine-rank saturation bound]].

[[theory/models_computation/sparse_transport/L8086_paid_primitive_height_obstruction/_index|L8086 states incompatibility of primitive-height forcing and its source budget]].

[[theory/models_computation/sparse_transport/L8087_source_line_gluing/_index|L8087 states source-line covariance and content-aware gluing]].
