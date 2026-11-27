---
name: research/models_computation/relational_induction/prefix_grafts/evidence
desc: "Exact full-carry bounds, complete block-class decisions, native witnesses, a finite ladder catalogue, and controls."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# research/models_computation/relational_induction/prefix_grafts/evidence

[[research/models_computation/relational_induction/prefix_grafts/_index|..]]

[[research/models_computation/relational_induction/prefix_grafts/evidence/main.py|main.py]]: ...

***

This evidence supports the author-recorded claims L8250 through L8254
and the exact finite observations in
[[research/models_computation/relational_induction/prefix_grafts/_index|the prefix-graft construction]].
No independent verification or formalization is asserted.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/prefix_grafts/evidence/main.py
```

The expected runtime is under a minute on one CPU, with less than
512 MiB of memory. Only standard Python exact integers and fractions
and the repository evidence harness are required. The `--quick` flag
runs the same coverage. Success is exit0 from `Checker.finish()`;
explicit checks remain active under optimized Python. No output cache
or external file is required.

The retained input `assets/ladder.json` contains3189 exact native word
pairs and their binary cylinders. The checker reconstructs their affine
identities and whole guards, verifies disjointness, and counts exactly
293514 covered odd residues modulo2^20. The bound is finite.

The analytical prefix theorem is tested by a complete small parameter
calibration, including84830 candidate words and3924 integral clauses.
Its proof, rather than this calibration, carries the arbitrary-run
quantifier. For L8253 the complete finite arithmetic is part of the
proof: all297 one-block cases and the entire4832899-case two-block
box within the proved bounds are traversed. An anchor-pruned traversal
checks the same two-block result by a different enumeration. Both are
author checks, not independent review.

Other checks reconstruct the bounded-prefix examples, all original
price boundary comparisons,24 full source/half-ladder replays, the
287-digit compatible deeper guard, the compound rational denominator
and its5000-count resonance window, and one fixed positive integer's
complete pre-descent one-block inverse test. Exact formulas determine
the input integer, so its hundreds of digits need not be copied into a
cached trajectory. Both native control-cycle pairs remain disjoint.

These checks establish their displayed finite arithmetic and word
certificates. They supply no complete all-prefix decision, no arbitrary
fixed-integer guard selector, and no global convergence conclusion.
