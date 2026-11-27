---
name: theory/g0_cycles/L2461_two_interior_cycle_exclusion
desc: "Integer landing pins exclude a complete cyclic language with two differing repeated interiors."
tags: []
sources: []
id: L2461
statement: |
  Put A=110 and B=11100 in shortcut bits. No positive ordinary
  3x+1 cycle has one primitive period cyclically parsed as
  (A^p B^q)^j (A^r B^s)^ell with all six parameters positive.
  The parameters and the number of repetitions are unbounded. More
  generally, a hypothetical ordinary A/B cycle parsed into tau powers
  of simple pairs satisfies K<(12/7)G_tau log2 U_min+6G_tau-4tau,
  where G_tau=sum_(i<tau)(9/7)^i and U_min=(m+5)/4. This estimate
  is not uniform in tau. Arbitrary internally oscillating base blocks
  and arbitrary nonbinary sources are outside the exclusion.
status: proved
tier: 0
depends_on: ["L2459", "L2921"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2461_two_interior_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2461_two_interior_cycle_exclusion/_proof|_proof]]: Complete author argument with its exact hypotheses, dependencies and controls.

[[theory/g0_cycles/L2461_two_interior_cycle_exclusion/evidence/_index|evidence/]]: Deterministic exact evidence for the stated domain, with no cached-success premise.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
the complete argument and its limits. The [evidence](evidence/_index.md)
recomputes the declared exact checks. No independent review, Lean
verification or solution of L526 is claimed.

**Dependency roles.** [[theory/g0_cycles/L2459_nonbinary_landing_exclusion/_index|L2459]]
supplies the ordinary one-pair exclusion needed when its displacement Z
vanishes. [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies m>=33 and the explicit all-cycle minimum upper bound. The
corrected pins, minimum location and two-interior finite reduction are
proved here.

The [[research/g0_cycles/integral_return_folding/closure_and_landing|closed-source
sketch]] uses the result only at its stated scope and retains the
missing ordinary-source coverage.

## Roadmap

The stated result has no remaining obligation at author standing.
The whole-source supplier remains open in the linked research account.
