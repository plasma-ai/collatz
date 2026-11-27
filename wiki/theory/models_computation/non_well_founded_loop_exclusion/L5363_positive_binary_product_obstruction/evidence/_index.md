---
name: theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence
desc: "Exact finite parity-suffix segments and positive-word examples, including a binary matrix with a zero column."
tags: []
sources: []
created: 2026-10-27T00:57:52Z
updated: 2026-10-27T00:57:52Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` checks two rational binary matrix pairs on all words of
lengths zero through eight. One has the identity as its first matrix;
the other has a zero column. Both have a positive second matrix and
a common positive right eigenvector. The checks distinguish a positive
right factor from the opposite product order, which can retain a zero
column under every power.

The finite parity check constructs all one- through four-bit suffixes,
both following parities, and one through eight repetitions of each
associated parity block, then checks every step of the resulting actual
positive-integer trajectories. It checks 480 prescribed segments.

Run from the repository root with
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence/main.py`.
The standard library and the repository's Checker are used, with exact
integer and rational arithmetic; expected runtime is a few seconds.
These checks have finite scope and do not certify the analytic proof.
