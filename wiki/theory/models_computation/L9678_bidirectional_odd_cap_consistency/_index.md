---
name: theory/models_computation/L9678_bidirectional_odd_cap_consistency
desc: "Bidirectional odd-cap propagation is an exact finite decision procedure; forward-only caps have positive false fixed points."
tags: []
sources: []
id: L9678
statement: |
  For odd p>=3, c in {-1,1}, a positive exponent word and finite
  positive odd initial upper caps H_i, repeatedly lower each cap by
  the forward and backward rules in the proof, stopping on a nonpositive
  cap or a stable full sweep. This terminates. A positive stable cap
  vector is exactly a closed positive odd source satisfying
  2^(e_i)H_(i+1)=pH_i+c and lying below the initial caps; every such
  source is preserved. In contrast, for 3x+1 and word (1,1,1,1,4),
  the forward-only rule has the positive fixed vector (7,11,17,25,37),
  whose equation defects are (0,0,-2,-2,0), so it is not a cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9678_bidirectional_odd_cap_consistency

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9678_bidirectional_odd_cap_consistency/_proof|_proof]]: Bidirectional odd-cap propagation is an exact finite decision procedure; forward-only caps have positive false fixed points.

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
