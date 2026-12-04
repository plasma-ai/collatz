---
name: theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries
desc: |
  Every finite repeated exponent word has arbitrarily large ordinary representatives whose full Pell indices are all one.
tags: []
sources: []
id: L10646
statement: |
  For every nonempty word w of positive integers and every R>=1,
  there are arbitrarily large positive odd integers n, prime to 3,
  whose first R*len(w) accelerated 3x+1 exponents are exactly w repeated R
  and whose row units 6n_i+1+sqrt((6n_i+1)^2-1) all have full index one
  in the least positive integer-coefficient norm-one unit of their
  squarefree quadratic fields. Neither exact periodicity nor a single
  infinite all-fundamental orbit is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10646_repeated_fundamental_itineraries/_proof|_proof]]: Every finite repeated exponent word has arbitrarily large ordinary representatives whose full Pell indices are all one.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
all hypotheses. No independent examination or whole-cycle exclusion is claimed.
The finite witnesses and computational reductions are rebuilt by [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the exact junction evidence]].

## Roadmap

This extends the finite exponent-one obstruction to every prescribed
finite repeated itinerary. It blocks finite-window properness arguments,
while leaving [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|return-dependent extraction]] open.
The proof does not consume L10642 or L10643.
