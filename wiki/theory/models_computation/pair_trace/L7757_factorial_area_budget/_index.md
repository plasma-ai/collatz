---
name: theory/models_computation/pair_trace/L7757_factorial_area_budget
desc: "Open factorial relaxation of the source-dependent coefficient-area bound, sufficient for a unit-logarithmic Abel estimate."
tags: []
sources: []
id: L7757
statement: |
  For every ordinary positive integer m under shortcut Collatz, let o_u
  count odd inputs before u and sigma=min{u>=1:3^o_u<2^u}, or infinity.
  For every integer 1<=H<=sigma, the proposed inequality is
  3^(sum_{u=0}^{H-1}o_u) <= 2^(H*(H-1)/2)*(m+1)^H*H!.
status: open
depends_on: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:35:28Z
---

# theory/models_computation/pair_trace/L7757_factorial_area_budget

[[theory/models_computation/pair_trace/_index|..]]

***

This is the signed factorial budget, denoted FACT. The
[[theory/models_computation/pair_trace/L7753_coefficient_area_budget/_index|open area bound L7753]]
implies it by omitting the factor $H!$. Neither unrestricted statement is
proved. No converse from qualitative coefficient extinction is asserted.

The [[research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier|conditional supplier construction]]
proves that FACT implies a unit-logarithmic Abel upper bound, hence
coefficient extinction by L7756. It also gives explicit symbolic stopping
and original-interval discrepancy constants under FACT and L6000.
The [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|signed run-valuation identity]]
is an exact reformulation, with its cut and terminal phases retained.

## Verification

Open, with no tier. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
checks original cuts, long fixed sources, structured finite realizers and
the control-map failures. Such checks do not prove the unrestricted input.

## Roadmap

- [ ] Prove or refute the signed budget using the actual ordered integer
  phases; the absolute-burst envelope and linear local drift do not supply it.
- [ ] If its explicit source budget fails, attack the source-dependent
  logarithmic Abel upper bound with coefficient less than $40/39$.
