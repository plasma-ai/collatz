---
name: theory/models_computation/L12893_current_letter_kernel_collapse
title: "L12893: Current-letter kernels collapse to scalar shifts"
desc: "Two current-letter offsets on the full 1,5 pair support give only scalar smoothing or its forward shift."
tags: []
sources: []
id: L12893
statement: |
  Consider a positive ordinary native 3x+1 source with exponents in {1,5}, containing all four adjacent pairs 11,15,51,55, and E<2n. Let a kernel have a common rational coefficient K>0, rational offset rho_1 or rho_5 depending only on the current source exponent, power loads t_i=2^d_i=K+2^a_i rho_(a_(i+1))-3rho_(a_i), and positive target exponents b_i=a_i-d_i+d_(i+1). After scaling so the 11 load is 1, every such kernel is the scalar two-level kernel with high/low load ratio 2^q, 0<=q<=4, or its forward shift with ratio 2^(q-4), 4<=q<=8. If the coefficients belong to Z[1/6], its target is the original orbit shifted by zero, one or two odd steps. The interior nonsmooth cases have an ordinary target exactly when 5 divides x_i+1, the same guard as scalar smoothing. Hence this current-letter offset class adds no coverage on the remaining mod-5 resonant sources.
status: proved
tier: 0
depends_on: [L12888]
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:40:51Z
---

# L12893: Current-letter kernels collapse to scalar shifts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12893_current_letter_kernel_collapse/_proof|_proof]]: Binary power-load elimination reduces the two offset states to scalar maps.

[[theory/models_computation/L12893_current_letter_kernel_collapse/evidence/_index|evidence/]]: Exact current-letter elimination, native ranges and literal shifts.

***

**Statement.** Consider a positive ordinary native 3x+1 source with exponents
in {1,5}, containing all four adjacent pairs 11,15,51,55, and E<2n. Let a
kernel have a common rational coefficient K>0, rational offset rho_1 or rho_5
depending only on the current source exponent, power loads t_i=2^d_i=K+2^a_i
rho_(a_(i+1))-3rho_(a_i), and positive target exponents b_i=a_i-d_i+d_(i+1).
After scaling so the 11 load is 1, every such kernel is the scalar two-level
kernel with high/low load ratio 2^q, 0<=q<=4, or its forward shift with ratio
2^(q-4), 4<=q<=8. If the coefficients belong to Z[1/6], its target is the
original orbit shifted by zero, one or two odd steps. The interior nonsmooth
cases have an ordinary target exactly when 5 divides x_i+1, the same guard as
scalar smoothing. Hence this current-letter offset class adds no coverage on
the remaining mod-5 resonant sources.

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md); the [evidence description](evidence/_index.md)
states the exact executable scope. No independent review or formal
verification is asserted.

**Dependency role.** [[theory/models_computation/L12888_ordinary_context_smoothing/_index|L12888 supplies the scalar ordinary-recovery guard used after the classification]].

**Application.** [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The ordinary-source selector sketch]]
uses this result at its stated scope. The complete L526 supplier remains open.

## Roadmap

The displayed statement is proved at author-recorded standing. The open
extension is a source-forced choice on the remaining ordinary cycles,
with native closure and strict complete-height decrease simultaneously.
