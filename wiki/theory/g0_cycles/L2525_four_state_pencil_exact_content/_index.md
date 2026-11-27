---
name: theory/g0_cycles/L2525_four_state_pencil_exact_content
desc: >-
  L2525: A primitive minimum-66 literal source has a false common five-root through four actual stable observations.
tags: []
sources: []
id: L2525
statement: >-
  Every primitive positive literal unit source, normalized at a
  minimum-discrepancy cut and with all phase values at least three,
  satisfies gcd(D,Pcal_4)=g for the actual four-state coefficient
  content of L2522.
status: refuted
tier: 0
depends_on: [L2494, L2522]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2525_four_state_pencil_exact_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2525_four_state_pencil_exact_content/_refutation|_refutation]]: Full argument location and exact author scope for L2525.

***

The normalized word

```text
(2,3,1,1,1,2,2,1,3,2,1,1,1,2,1,2,1)
```

has D=5077565, N_0=1460071501, minimum numerator 336034931
and g=1. Modulo five, the root -3 annihilates the upper anchor,
the entry and h_0,h_1,h_2,h_3. Its value on h_4 is one.
This refutes exact content for either three or four observations,
even after adjoining the entry polynomial. The actual C_2 is one,
so intersecting with C_2 removes this witness's surplus.

L2494 gives the actual states; L2522 gives the root criterion.
The strict supplier L2526 is not refuted.

The [refutation](_refutation.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] supplies the actual stable observations; [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] converts the common five-root into content divisibility.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated refutation. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
