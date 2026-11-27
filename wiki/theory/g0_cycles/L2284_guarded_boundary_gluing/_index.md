---
name: theory/g0_cycles/L2284_guarded_boundary_gluing
desc: "Exact transport of mixed arithmetic cylinders and a sufficient-depth criterion that glues every guarded hole return into the original integer cycle."
tags: []
sources: []
id: L2284
statement: "Let a positive rational 3x+1 odd cycle with denominator coprime to 6 lie below 4b, where b=2^H and H>=0. Suppose it meets the hole set h=3 modulo 4, (4b-1)/3<=h<2b, and cut it at every such visit. At each cut retain the complete first-return exponent word, every intermediate dyadic binade and first-return guard, the next cut's first exponent 1, and the preceding m odd exponents. If 12*3^m>=2b+1, every resulting source cylinder contains an ordinary integer if and only if the given rational cycle is integral. In that case any selected representatives glue at every cut. More generally, for odd q>=3 and odd c, the mixed cylinder with past word p and future word f maps bijectively under T_f to the odd past-pf cylinder, including its absolute residue and every transported real guard."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:15:32Z
---

# theory/g0_cycles/L2284_guarded_boundary_gluing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2284_guarded_boundary_gluing/_proof|_proof]]: Affine transport of absolute congruence classes, exact real guard cells, and boundary equality by ordinary integer spacing.

***

The [_proof.md](_proof.md) is an author-recorded elementary argument.
Congruences of rationals use denominators invertible at the stated
moduli. A cylinder is the set of ordinary integer sources obeying one
shared past and future word, intersected with all the pulled-back real
guards. Its edges are literal integer paths.

This is a compatibility theorem. It does not show that any cylinder is
empty for a nontrivial positive integer cycle. In the
[[research/g0_cycles/dyadic_hole_lifting/_index|full hole-lifting sketch]],
the remaining strict exclusion is still target-equivalent. No bound on
the return alphabet, return length, or cyclic ordering is assumed here.

[[theory/g0_cycles/L2285_ordered_balanced_return_paths/_index|L2285]]
shows why a fixed shallow depth, both endpoint orders, and equality of
total source and target sums cannot replace sufficient-depth gluing.
That counterexample is a family of integer paths whose endpoints fail
to join, rather than one integer orbit.

## How to verify

Read the proof, including the extra target exponent and the interval
transport. The finite tests accompanying
[[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|the absolute-context analysis]]
check the formulas on explicit rational words and preserve the 3x-1
cycles through 5 and 17 and the 5x+1 cycles through 13 and 17.
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/evidence/main.py`.
The tests illustrate the criterion and do not replace its uniform proof.
No independent verification is claimed.

## Roadmap

The stated transport and gluing assertions are complete. A strict
3x+1 exclusion of a nontrivial glued cycle remains open.
