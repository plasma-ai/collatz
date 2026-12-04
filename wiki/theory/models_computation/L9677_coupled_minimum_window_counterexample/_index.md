---
name: theory/models_computation/L9677_coupled_minimum_window_counterexample
desc: "A complete positive source retains one ordinary candidate through every eligible short mixed window and every proper height cap."
tags: []
sources: []
id: L9677
statement: |
  The exponent array coupled_4255.json in the specified source-window
  evidence assets defines a primitive positive 3x+1 source with K=306,
  A=485, unique minimum and strict backward record at zero, all rotations
  above three and all maximal-block quotients above one. Its record
  threshold is theta=131072=2^17. Every mixed window with f,b>=0,
  f+b<=17 and 2^(E_f+1)3^b>=theta has least odd residue 4255;
  there are exactly 92 such windows. The candidate 4255 exceeds the
  actual source minimum and satisfies every proper forward and backward
  minimum inequality and upper cap transported from U=K2^A/(3D).
  It is not a closed integer source: its first forward itinerary defect
  is at edge 19. The longer-window literal vector specified in the proof
  has mass 78944694, height 43119260, support four and image in (-2,0).
status: proved
tier: 0
depends_on: [L9674]
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9677_coupled_minimum_window_counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9677_coupled_minimum_window_counterexample/_proof|_proof]]: A complete positive source retains one ordinary candidate through every eligible short mixed window and every proper height cap.

***

The [proof](_proof.md) gives the exact conventions, argument and limits.

**Dependency roles.** [[theory/models_computation/L9674_record_span_strict_pair_bound/_index|L9674 identifies consecutive records as first-contraction endpoints]],
which supplies the unique-record forward multiplier premise used for all
proper height transports.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames literal source constructions and their exact finite counterexamples]].

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/_index|exact replay]]
checks the stated finite witnesses, original-source arithmetic and native
controls. It is an author check, not independent verification or a Lean
proof. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|complete-source selection argument]]
keeps the universal ordinary-source gap explicit.

## Roadmap

The stated result has no remaining mathematical obligation at author
standing. It does not solve the universal residual supplier or L526.
