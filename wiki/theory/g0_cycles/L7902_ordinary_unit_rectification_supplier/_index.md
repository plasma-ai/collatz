---
name: theory/g0_cycles/L7902_ordinary_unit_rectification_supplier
desc: "The odd-half-period changing-height unit source still needs a positive ordinary half target with full D-integrality."
tags: []
sources: []
id: L7902
statement: |
  Every positive ordinary literal 3x+1 cycle avoiding 1, with
  primitive odd period 2t for odd t, exponent total 2a, and
  nonconstant absolute half-height
  H_i=abs(sum_(j=0)^(t-1)e_(i+j)-a), supplies a positive ordinary
  literal 3x+1 cycle represented by a positive t-letter word v
  of total a. Equivalently, some such v has
  (2^a-3^t) dividing rho(v). The target avoids 1 and has strictly
  smaller original primitive odd and shortcut periods.
status: open
depends_on: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7902_ordinary_unit_rectification_supplier

[[theory/g0_cycles/_index|..]]

***

This is the restricted source-to-target assertion. The source is
one ordinary positive integer cycle with literal forcing one;
a rational cycle, a separately integral S loop, or an independently
chosen sign row is not an antecedent.

**Standing.** Open. The statement is not a proof of L526, and no
strictly weaker keystone or independent verification is claimed.
Even half periods, constant absolute height, the availability of
an even-even reduction, and omitted odd-gcd or coprime coverage
remain separate obligations.

[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the target consumer and an equivalent unrestricted height formulation]].
It proves that existence of a positive t-word v of total a with
$D\mid\rho(v)$ suffices, with all rank and positivity conditions.
It does not supply v.

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|editable rectification argument]]
keeps the missing selection implication explicit.
The [[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_index|compatible one-cut protocol is excluded]].
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|finite joint-source correction procedure]]
constructs all targets in its positive box and verifies the finite
upper bit boundary. Its nonemptiness for every eligible unit source
remains open, as does completeness of the box for unrestricted
target existence. Exact-zero switch charge is excluded by
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903]].
[[theory/g0_cycles/L7904_ordinary_u_denominator_descent/_index|L7904 refutes dropping ordinary S]].
The separate [[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|finite-path non-reversal assertion]]
would establish the implication by source exclusion and is also open.
