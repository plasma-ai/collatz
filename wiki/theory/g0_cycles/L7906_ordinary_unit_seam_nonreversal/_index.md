---
name: theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal
desc: "Open exclusion of the unique possible reversing point for ordinary positive unit paths with a returned sum and exchanged valuations."
tags: []
sources: []
id: L7906
statement: |
  Let a,H,t be positive integers with t odd. For positive ordinary
  odd unit paths x_0,...,x_t and y_0,...,y_t with all values greater
  than 1, let their exact positive exponent words have totals
  a+H and a-H, respectively.
  If x_0+2^H*y_0=2^H*x_t+y_t, then
  (x_0-2^H*y_0)*(2^H*x_t-y_t)>=0.
status: open
depends_on: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T18:54:03Z
---

# theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal

[[theory/g0_cycles/_index|..]]

***

This is an ordinary finite-path non-reversal assertion. Its sum
condition gives D=2^a-3^t>0. Since all odd values are at least 3,
each normalized row grows by a factor at most 10/3 before the
common divisions. Adding the endpoint inequalities gives
2^a<=(10/3)^t and hence a<2t.

[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_index|L7905 gives an equivalent residue-class/interval test]]
for each pair of words. It proves that at most one reversing
ordinary pair is possible; locating that point outside the open
interval is unproved.

**Standing.** Open. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|retained complete-cell and bounded-path tests]]
find no counterexample in their stated domains. They do not prove
this statement.

[[theory/g0_cycles/L7916_finite_seam_start_bound/_index|The exact numerator maximum supplies a proved start cutoff]] for the entire (17,27) cell,
all H=1,...,10. Its complete census has 117 seams and zero reversals.
The general residue-location question remains open.

A primitive source in
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902]]
can be rotated so h_0=H>0. Its two halves give the paths here, with
U_t=-U_0 and U_0 nonzero. Thus this assertion would exclude the
source and establish L7902 by antecedent exclusion. It demands more
than the conditional rectification implication; no claim of strict
logical strength, weaker-keystone status, or target construction is
made. It is a parallel route, not the existence proof for the
bounded correction procedure.

## Roadmap

Prove the unit-specific location of the one possible residue point,
or produce an ordinary positive unit counterexample satisfying
the exchanged valuation condition. Returned sum alone has an
explicit counterexample and cannot replace that condition.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift|finite-path defect identity]] separates reversal,
where U_0*U_t<0, from actual exchanged values, where delta=0.
The latter imposes M*U_0=g. A complete crossing-word census that
imposes delta=0 does not cover all finite paired paths in this claim.
For nonexchanged reversal, the identity gives the necessary bound
|g|>4*3^t*2^H, without excluding the exchanged case. A rotation
inside a nonclosed pair need not retain its returned-sum seam.
