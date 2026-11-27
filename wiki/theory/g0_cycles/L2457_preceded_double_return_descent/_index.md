---
name: theory/g0_cycles/L2457_preceded_double_return_descent
desc: "A complete eight-state context fold descends Q O P P Q returns preceded by P, with arbitrary legal continuation."
tags: []
sources: []
id: L2457
statement: |
  Put O=1, P=110, Q=11010 and R=Q O P P Q in shortcut bits.
  Let w present one primitive nontrivial positive ordinary 3x+1 cycle,
  with a complete cyclic parsing into P,Q,R containing R, and with
  every R immediately preceded by P. Then w has an ordinary positive
  target with the same shortcut length A and odd count K and at least
  one fewer cyclic 10 exit per R block. Its primitive target is
  nontrivial and has strictly fewer exits than w.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2457_preceded_double_return_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2457_preceded_double_return_descent/_proof|_proof]]: The complete author argument, precise coverage and controls.

[[theory/g0_cycles/L2457_preceded_double_return_descent/evidence/_index|evidence/]]: Exact finite obligations and sign or multiplier controls for L2457.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete argument with its exact scope. The [evidence](evidence/_index.md)
recomputes the finite obligations and controls; no independent verification
or Lean warrant is claimed.

The [[research/g0_cycles/integral_return_folding/_index|whole-source
sketch]] uses this result only at its stated language or construction
class. It supplies no complete coverage of L526.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/g0_cycles/integral_return_folding/source_conditioned_targets|source-conditioned
supplier]] retains the missing ordinary cyclic coverage and the tested repairs.
