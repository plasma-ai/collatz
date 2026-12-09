---
name: theory/g1_tower/L3468_parity_cylinder_reciprocal_bound
desc: All-deep integer orbits have subpolynomial anchor counts and summable negative powers; a nonsummable orbit must recur through every finite parity word.
tags: []
sources: []
id: L3468
statement: |
  On a divergent positive shortcut-T orbit whose successive odd-run
  depths tend to infinity, the number of anchor values at most X is
  O_epsilon(X^epsilon) for every epsilon>0, and sum_t T^t(n)^(-p)
  is finite for every p>0. More generally, on any divergent positive
  shortcut-T orbit, if a fixed finite parity word is absent from a
  tail, then sum_t 1/T^t(n) is finite.
  Thus a divergent orbit with nonsummable reciprocals contains every
  finite parity word infinitely often. For consecutive odd values x_i,
  with e_i even letters before the i-th odd letter, convergence of the
  real raw source sum_i 2^e_i(2/3)^i is equivalent to sum_i 1/x_i<infinity.
  None of these statements excludes rapidly divergent integer orbits.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3468_parity_cylinder_reciprocal_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_proof|_proof]]: An elementary automaton estimate combined with actual integer parity cylinders gives subpolynomial anchor counting and reciprocal summability.

[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/evidence/_index|evidence/]]: Exhaustive small automata, exact growth certificates, control parity bijections and forbidden-word bounds.

***

**Standing.** Author-recorded proof, tier 0; no independent examination
or whole-target solution is claimed. [_proof.md](_proof.md) proves the
finite automaton bound, the one-integer cylinder count and both
corollaries. `evidence/main.py` checks the finite automata and exact
rational certificates, the parity bijections on three control maps, and
the forbidden-word estimate.

H1 only requires increasing depths at pd times, so its shallow gaps are
outside the all-deep hypothesis. [[theory/g1_tower/L3469_pd_reciprocal_mass/_index|L3469 extends the counting argument to pd runs under arbitrary H1]].
The excluded formal slow schedules and the remaining source branches
are described in
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/source_branch_bounds|the source-branch argument]].

## Roadmap

The stated all-deep reciprocal summability and parity-word recurrence theorems are closed at author standing (tier 0; no independent review or Lean formalization). Extending reciprocal control beyond all-deep and pd-run segments to arbitrary H1 shallow gaps in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/source_branch_bounds|the source-branch argument]] remains open.
