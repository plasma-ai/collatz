---
name: theory/g1_tower/L3611_maximal_subtraction_suffix
desc: The guaranteed high suffix of a maximal binary one-run after positive subtraction is already maximal, so completing that suffix adds no capacity.
tags: []
sources: []
id: L3611
statement: |
  Let z>=b>=1 be integers, y=z-b, and let [L,U) be a maximal
  all-one interval of the finite binary expansion of z, with
  bit U zero and, when L>0, bit L-1 zero. Put
  t=max(L,bit_length(b)). If t<U, define
  t'=t when bit t of y is one, and t'=t+1 otherwise.
  Whenever t'<U, the interval [t',U) is a maximal one-run of y.
  Consequently, the nonempty guaranteed suffixes obtained by
  the phase-specific high-cut subtraction rule from maximal
  intervals cannot be lengthened by maximal-run completion.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:07:55Z
---

# theory/g1_tower/L3611_maximal_subtraction_suffix

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3611_maximal_subtraction_suffix/_proof|_proof]]: Subtracting below the cut decrements the high quotient at most once, and either outcome leaves a zero immediately below the retained suffix.

[[theory/g1_tower/L3611_maximal_subtraction_suffix/evidence/_index|evidence/]]: Exact finite subtraction tests covering maximal surviving suffixes, erased last bits, and the distinct behavior of an unnecessarily high common cut.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary binary subtraction argument. It applies to the guaranteed
high suffix, not to all surviving bits below the cut.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion
analysis]] tests whether finishing transported suffixes inside their
actual maximal runs creates extra original-bank capacity. Starting with
maximal birth intervals and applying this particular cut, it cannot:
each surviving interval already has both maximal boundaries.
The [[theory/g1_tower/_index|G1 area]] supplies the target context.

The theorem does not exclude retaining fragments inside the discarded
region, selecting additional source runs, or proving the signed H1
supplier by another argument. Its finite evidence checks all
1<=b<=min(z,79), 1<=z<=2047. The research evidence separately tests
whole actual pd stretches with all phase prices retained.

## Roadmap

The maximality statement is closed at author standing. The missing
arithmetic estimate for accumulated packing loss on an actual H1 orbit
remains open in the linked research argument.
