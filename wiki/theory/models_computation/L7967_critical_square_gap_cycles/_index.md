---
name: theory/models_computation/L7967_critical_square_gap_cycles
desc: |
  L7967: Open exclusion of integer cycles driven by primitive roots of critical squares.
tags: []
sources: []
id: L7967
statement: |
  Let G_A(d)=2d/3 on integer inputs divisible by 3 and
  G_B(d)=floor((4d+1)/3). A critical word codes rotation by
  alpha=log2(3)-1, with A on [0,1-alpha), B on [1-alpha,1),
  including limiting boundary codings. For every primitive word v
  such that vv is critical, G_v has no ordinary-integer periodic
  point d>=4 with all iterates native.
status: open
depends_on: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7967_critical_square_gap_cycles

[[theory/models_computation/_index|..]]

***

This is an open supplier for short returns of an integer together with
its finite future word. It restricts the driver language of
[[theory/models_computation/L7963_no_aa_gap_cycles/_index|the no-AA cycle question]];
no logical strict-weakness assertion or keystone standing is claimed.

**Finite scope.**
[[theory/models_computation/L7964_critical_return_exclusions/_index|L7964]]
proves the assertion for primitive lengths below 190537.
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|L7965]]
reduces candidate nonconstant primitive cycles to an annular map and
its exact first returns. Acyclicity at all even annular minima would be
sufficient, but remains unproved.

## Roadmap

The [[research/record_depth_duality/annular_cycles/_index|native annular induction]]
must control its residue masks and boundary carries at every scale,
or supply an adequate cumulative spatial-gap estimate. Even an
all-period proof here only forbids short same-future returns: the
[[research/record_depth_duality/return_spacing|long-return and visit estimates]],
logarithmic gap survival, all-wide coverage and FAST remain open.
