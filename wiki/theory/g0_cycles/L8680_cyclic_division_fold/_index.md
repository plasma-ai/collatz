---
name: theory/g0_cycles/L8680_cyclic_division_fold
desc: "L8680: Cyclic absorption of a leading division folds a five-return actual library whenever each return has at least two loops of padding."
id: L8680
statement: >-
  Let an actual oriented half traversal of a positive unit integer
  cycle of physical period 2k consist of an odd number of the five
  matched returns with (l,B,C) equal to (3,7,25), (4,8,83),
  (6,12,923), (6,13,1819), (6,16,3635), using the paths retained
  with this claim's evidence. Suppose each return is preceded by
  a_j>=2 loops L(X)=(3X+1)/2 at the matched state Y=2X+1.
  With h(X)=59(X+1)/24-1, the cyclic division construction in the
  proof gives a closed nontrivial positive ordinary integer unit
  word of length k and the same half exponent sum. Its joined
  anchor at return j is h(X_j)/2^[a_j=2]. Thus this grammar cannot
  occur in a globally least period nontrivial unit countercycle.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8680_cyclic_division_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8680_cyclic_division_fold/_proof|_proof]]: Cyclic absorption of a leading division folds a five-return actual library whenever each return has at least two loops of padding.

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
