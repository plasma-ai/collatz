---
name: theory/g0_cycles/L2452_unbounded_run_minimum_descent
desc: "A common finite fold for all P O P^j Q runs preserves or lowers exits and strictly lowers the ordinary source minimum."
tags: []
sources: []
id: L2452
statement: |
  Put P=(1,2), Q=(1,2,2), O=(1), and W_j=P O P^j Q for j>=1.
  Suppose w presents one primitive positive ordinary 3x+1 odd cycle
  and admits a complete cyclic parsing into P,Q and any W_j, with
  unbounded and varying j allowed. Let E be its exit count, m its
  minimum, K its odd count and A its exponent sum. There is a positive
  ordinary target with the same K,A, at most E presented exits, and
  minimum at most (73m-28)/81<m. Its primitive root is nontrivial.
  Thus the lexicographic pair (primitive exit count, minimum) strictly
  decreases; a countercycle least for that pair cannot have this parsing.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:43:58Z
---

# theory/g0_cycles/L2452_unbounded_run_minimum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2452_unbounded_run_minimum_descent/_proof|_proof]]: An infinite compatible row family, a finite exit certificate, and strict descent at an actual ordinary minimum.

[[theory/g0_cycles/L2452_unbounded_run_minimum_descent/evidence/_index|evidence/]]: Exact loop identities for unbounded run length, all exit-potential inequalities, minimum-state tests and comparison controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
the entire infinite row family through a fixed P loop, gives a finite
exit certificate, and identifies the state at every source minimum.
The [exact replay](evidence/_index.md) checks these finite identities
and the positive rational zero-saving controls.

This resolves the P-preceded, nonempty P-run species in the
[[research/g0_cycles/integral_return_folding/finite_memory_folds|finite-memory
argument]]. Strict exit saving alone is false, even on positive
rational sources. The minimum is a second rank coordinate, compared
only after the original primitive exit count. The source is never
powered to obtain closure. The target need not belong to this grammar.

## Roadmap

The restricted descent is complete at author standing. Q-preceded
long runs, mixtures with O followed immediately by Q, and arbitrary
source coverage remain open; this does not prove L526.
