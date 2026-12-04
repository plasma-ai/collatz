---
name: theory/models_computation/L9671_elevated_local_residual_cylinders
desc: "Literal local residual cylinders can occur at arbitrary heights above the first admissible itinerary integer."
tags: []
sources: []
id: L9671
statement: |
  For an exponent-one 3x+1 edge b=(3a+1)/2 and every odd
  integer r, the vector (1+3r,-2r) represents a-r, has even coefficient
  sum 1+r and coefficient mass |1+3r|+2|r|. For r=4m+1, m>=0,
  its positive strict band is the interval (r,r+2), which contains no
  admissible odd integer a congruent to 3 modulo 4. Such intervals occur
  at arbitrary height, not only below the first positive itinerary integer.
  The complete word (1,1,1,1,1,5), with original D=295, realizes the
  r=9 band at consecutive rotations a=589/59, b=913/59, giving the
  literal residual 28a-18b=58/59 with mass 46, height 28 and support two.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:56:10Z
---

# theory/models_computation/L9671_elevated_local_residual_cylinders

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9671_elevated_local_residual_cylinders/_proof|_proof]]: Literal local residual cylinders can occur at arbitrary heights above the first admissible itinerary integer.

***

The [proof](_proof.md) gives the argument and its precise scope.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/evidence/_index|finite replay]]
checks exact source identities, counterexamples and native controls.
No independent review, Lean proof or exclusion of ordinary cycles is claimed.

## Roadmap

The stated result has no remaining mathematical obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/full_source_algebra/_index|source-selection argument]] explains why the universal
ordinary-source residual supplier remains open.
