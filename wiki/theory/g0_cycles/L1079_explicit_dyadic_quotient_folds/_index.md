---
name: theory/g0_cycles/L1079_explicit_dyadic_quotient_folds
desc: "Two explicit changing-height witnesses admit literal shorter cycles through dyadic quotients, with complete positive carry tables and twisted boundary closure."
tags: []
sources: []
id: L1079
statement: |
  For the explicitly displayed words w_10 and w_23, use zero-based
  rotation values x_i=rho(sigma^i w)/(2^sum(w)-3^length(w)).
  The values (x_7+61)/2 for w_10 and (x_5+473)/8 for w_23 lie on
  the respective literal target words
  (1,2,2,2,1,3,1,1,1,2) and
  (1,1,1,2,1,2,1,2,2,3,1,2,3,4,1,1,3,1,1,1,1,1,1).
  Their source primitive periods are 20 and 46; their target primitive
  periods are 10 and 23. The quotient carry recurrences and half-lift
  boundaries in the proof hold exactly. Under positive integer source
  closure these quotients give nontrivial positive odd integer targets.
  The displayed source cycles themselves are nonintegral.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1079_explicit_dyadic_quotient_folds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_proof|_proof]]: Two explicit changing-height witnesses admit literal shorter cycles through dyadic quotients, with complete positive carry tables and twisted boundary closure. Argument and scope.

[[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence/_index|evidence/]]: Exact evidence for L1079, with its declared finite domain and limits.

***

Write the source words as

```text
w_10 = (2, 1, 2, 1, 2, 1, 4, 2, 1, 3, 1, 1, 1, 1, 1, 1, 1, 2, 3, 1)
w_23 = (2, 1, 1, 2, 3, 1, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 1, 3, 2, 1, 1, 3, 2, 2, 2, 2, 1, 1, 1, 1, 3, 1, 1, 2, 2, 2, 2, 1, 3, 1, 1, 1, 1, 2, 1)
```

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
