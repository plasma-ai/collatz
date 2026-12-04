---
name: theory/models_computation/L12829_pinned_additive_cap_supplier/_refutation
desc: "The universal minimum-pinned raw-band supplier with comparison cap A+8 is refuted by a complete D=13 source."
tags: []
sources: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12829_pinned_additive_cap_supplier/_refutation

***

Take w=(1,1,1,2,3), so K=5,A=8,D=13. Its original rotations
are (227,347,527,797,601)/13. Direct substitution verifies every
3x+1 source row and closure. The minimum is the first coordinate, above
one. The word is primitive: a repetition factor would divide both 5 and 8.
The incoming exponent is 3 and outgoing exponent 1, so both minimum pins
hold. The exact height inequality is strict.

For n<=16 and 1<=k<n with D_u>0, the raw band permits only integers
r in (D_u*227/13-2,D_u*227/13+2). Enumerate this at-most-four-element
set, decode each constant, and check the two weak pins. This is exact by
[[theory/models_computation/L12828_full_pinned_comparison_catalogue/_index|the full comparison decision interface]].
The finite replay enumerates every pair and reports 12 pairs surviving
the broad real path range. The only decoded raw-band words are
W=11110100 and W^2, both with numerator zero. Therefore there is no
strict nonzero hit through A+8=16, contradicting the statement.

The exact word is retained in the comparison witnesses and cell sources;
the complete finite exclusion is recomputed by the raw-calibration group of
[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|the local evidence]].
It is also checked against direct binary enumeration in its small domains.
The other complete source (1,1,1,3,2), and (1,2,2), give additional raw
counterexamples at their respective caps. These are rational sources,
not ordinary nonterminal cycles. Failure of constant eight gives no
asymptotic refutation of every additive constant.
