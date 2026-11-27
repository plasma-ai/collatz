---
name: theory/g1_tower/L3900_odd_capped_run_source_minimum
desc: A pure odd run has the unique least positive source of its endpoint among incoming words with no more odd steps, at every clock.
tags: []
sources: []
id: L3900
statement: |
  Let T(x)=(3x+1)/2 at odd positive integers and T(x)=x/2 at even
  positive integers. Let d>=1 and m>=1 be integers. If a positive
  integer u reaches 3^d m-1 along a literal word with p<=d odd
  steps and e even steps, then
  u+1>=2^e(2^p 3^(d-p)m-1)+1>=2^d m.
  Equality u=2^d m-1 holds exactly for the word 1^d.
  Both the incoming length and the number of even steps are unrestricted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T16:19:56Z
---

# theory/g1_tower/L3900_odd_capped_run_source_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3900_odd_capped_run_source_minimum/_proof|_proof]]: Bounding each normalized even carry gives the exact minimum and its unique equality case without a length restriction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) covers all
incoming lengths. It has no independent examination or formalization.

The result supplies a necessary odd-count condition in the
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/_index|complete original-source construction]]:
at a run exit of a least positive H1 source, any smaller original must use
more odd steps than that run's depth. The cap is the local depth, not the
whole earlier original odd count. It cannot be applied afresh at successive
windows without accounting for that earlier count.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/evidence/_index|finite word and inverse-tree checks]]
test the formula and equality case; the proof supplies the universal scope.

## Roadmap

The stated minimum is closed at author standing. A construction with a
larger odd count still needs full integrality and strict original payment.
