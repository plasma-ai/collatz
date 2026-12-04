---
name: theory/models_computation/L9676_record_repeat_coverage_counterexample
desc: "One complete 306-letter source defeats record crowding, small block quotients, every strict mass-two pair and every expanding repeated block."
tags: []
sources: []
id: L9676
statement: |
  The exponent array repeat_counterexample.json in the specified
  source-window evidence assets defines a primitive positive 3x+1 source
  with K=306, A=485, original D=2^485-3^306, 4A<7K and every rotation
  above three. It has exactly one strict backward record, all actual
  maximal-block quotients above one, and all unequal full-list coordinates
  at distance greater than two. In its infinite periodic exponent sequence,
  every expanding repeated block B^r, r>=2, satisfies
  ((3^h-2^a)x_i+C)/2^(ar)>=2, with h,a,C from B. There are 131
  pairs (i,h), 0<=i<K and 1<=h<K, admitting an expanding repeated
  block, each evaluated at its maximal repeat count. Nevertheless the
  mixed-window vector 51E_5+149E_300-2650E_0+1144E_1 has even sum,
  mass 3994, height 2650, support four and image in (-2,0). Thus the
  stated record/pair/block/repetition coverage rule is false on this
  rational-source domain, without refuting an ordinary-source supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9676_record_repeat_coverage_counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9676_record_repeat_coverage_counterexample/_proof|_proof]]: One complete 306-letter source defeats record crowding, small block quotients, every strict mass-two pair and every expanding repeated block.

***

The [proof](_proof.md) gives the exact conventions, argument and limits.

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
