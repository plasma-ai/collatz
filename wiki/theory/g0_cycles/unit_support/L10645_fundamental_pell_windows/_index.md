---
name: theory/g0_cycles/unit_support/L10645_fundamental_pell_windows
desc: |
  Every finite length admits arbitrarily large positive ordinary exponent-one paths with all full Pell indices equal to one.
tags: []
sources: []
id: L10645
statement: |
  For every integer L>=1 there are arbitrarily large positive integers q
  such that n_i=q 3^i 2^(L+1-i)-1, 0<=i<=L, are positive odd integers
  prime to 3, satisfy 3n_i+1=2n_(i+1) for i<L, and every unit
  6n_i+1+sqrt((6n_i+1)^2-1), i<L, is the least positive
  integer-coefficient norm-one unit of its squarefree quadratic field.
  Thus every row has full Pell index one. No assertion about a single
  infinite orbit or an exact periodic return is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:34:19Z
---

# theory/g0_cycles/unit_support/L10645_fundamental_pell_windows

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10645_fundamental_pell_windows/_proof|_proof]]: Every finite length admits arbitrarily large positive ordinary exponent-one paths with all full Pell indices equal to one.

***

**Standing.** Author-recorded, tier 0. The [counting proof](_proof.md)
constructs arbitrarily long ordinary windows with no proper full-index row.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|exact witness driver]]
rebuilds the twenty-row example and the native and rational controls.

This refutes extraction based only on the presence of a sufficiently long
finite exponent-one window. It leaves
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|extraction from an exact positive periodic return]]
open.

## Roadmap

The displayed construction is proved at author standing; nothing in it is open.
