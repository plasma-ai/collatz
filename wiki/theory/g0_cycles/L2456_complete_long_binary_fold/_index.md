---
name: theory/g0_cycles/L2456_complete_long_binary_fold
desc: "A two-state integer fold descends complete binary run grammars with unbounded and varying run lengths."
tags: []
sources: []
id: L2456
statement: |
  Put O=1 and B_k=1(10)^k in shortcut bits. Let w present one primitive
  nontrivial positive ordinary 3x+1 cycle and admit a complete cyclic
  parsing into B_k (k>=1) and O B_k (k>=3). There is an ordinary positive
  target with the same shortcut length A and odd count K. Its presented
  cyclic 10-exit saving is exactly the number of B_k blocks with k>=2,
  plus the number of O B_3 blocks, plus twice the number of O B_k blocks
  with k>=4. This saving is positive. The primitive target is nontrivial
  and has strictly fewer exits than w.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2456_complete_long_binary_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2456_complete_long_binary_fold/_proof|_proof]]: The complete author argument, precise coverage and controls.

[[theory/g0_cycles/L2456_complete_long_binary_fold/evidence/_index|evidence/]]: Exact finite obligations and sign or multiplier controls for L2456.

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
