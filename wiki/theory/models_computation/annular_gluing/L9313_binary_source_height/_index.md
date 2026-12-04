---
name: theory/models_computation/annular_gluing/L9313_binary_source_height
title: "Native binary source-height bound"
desc: "Open quantitative supplier GH for binary integer escape; tested exhaustively only through 41 signed steps."
tags: []
sources: []
id: L9313
statement: "For every integer t>=0 and positive integers k_0,...,k_t with phases delta_0,...,delta_t in {0,1}, if 128k_(i+1)-243k_i=delta_(i+1)-delta_i for 0<=i<t and 128k_i-delta_i=106 modulo 115 for 0<=i<=t, then k_0>=64^t."
status: open
depends_on: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T16:01:16Z
---

# Native binary source-height bound

[[theory/models_computation/annular_gluing/_index|..]]

***

This is GH. Each pair (k_i,delta_i) encodes the positive native source
y_i=128k_i-delta_i and odd n_i=(36y_i-251)/115. The phase must be
retained; nonzero signed digits alternate. One common positive integer
supplies the whole prefix, rather than independent CRT sources at each step.

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|signed dictionary and exact modular optimization]]
explain the mechanism. GH would imply
[[theory/models_computation/L9568_binary_macro_exclusion/_index|GE_bin]] by bounding the length for a
fixed source. No converse rate estimate or strictly weaker classification
relative to Collatz is claimed. The
[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_index|stopped bank]] consumes GH as an
explicit unproved premise.

## Roadmap

- [x] Exhaustive validity for 0<=t<=41 is filed as
  [[theory/models_computation/annular_gluing/L9314_finite_binary_source_height/_index|a finite theorem]].
- [ ] Prove uniform separation of the native constant from the correlated
  modular half sums, or replace64^t by a proved lower bound tending to infinity.

The relaxed statement without the native coset is false at phase 1 k=59
mapping to phase 0 k=112. The native zero-lift witness recorded in the
research account refutes a fixed two-zero-lift prohibition, not GH.

## Standing

Open, with no tier. Finite tests and exact refutations of local supplier
classes do not settle this statement.
