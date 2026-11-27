---
name: theory/g0_cycles/L8679_critical_return_fold
desc: "L8679: The actual three-state return grammar folds with one common affine map, for every amount of loop padding."
id: L8679
statement: >-
  Suppose a connected positive unit integer cycle has an actual
  oriented half traversal of k edges formed from an odd number of
  the R_A returns of L8677, with any nonnegative numbers of L loops
  between them, and its physical period is 2k. At its actual return
  anchors define h(X)=(11X+2)/9. Replacing each L by the literal
  exponent 1 and each R_A by the literal word (2,3,2) gives one
  closed nontrivial positive ordinary integer unit cycle with k
  odd rows. Thus this grammar is impossible for a globally least
  period nontrivial unit countercycle.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8679_critical_return_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8679_critical_return_fold/_proof|_proof]]: The actual three-state return grammar folds with one common affine map, for every amount of loop padding.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Dependency roles.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies the closed localized integrality and strict-period consumer]].

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated conditional result or obstruction is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
