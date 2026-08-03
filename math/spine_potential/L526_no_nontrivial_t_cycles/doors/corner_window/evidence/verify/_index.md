---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify
desc: |
  Adopted keeper legs from non-author verification cycles of this
  door's pages -- durable copies of verification evidence that
  otherwise rides only node scratch. relative_phase_wall_epsilon_
  keeper.py: the avoid-side epsilon certificate of relative_phase_wall
  re-derived by the root countersign's disjoint route (stdlib decimal,
  120 digits cross-checked at 150: g = A ln2 - K ln3 > eps/(1-eps)
  with eps = 2^-74 + 2^-100, ratio 1.681305), covering the leg the
  steward harness's hit-side control never exercised; discriminating
  control --control eps73 (one bit stronger, must fail) exits 1.
tags: []
sources: []
created: 2026-08-01T09:15:00Z
updated: 2026-08-01T08:59:47Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify/relative_phase_wall_epsilon_keeper.py|relative_phase_wall_epsilon_keeper.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify/relative_phase_wall_epsilon_keeper_control_run.log|relative_phase_wall_epsilon_keeper_control_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/verify/relative_phase_wall_epsilon_keeper_run.log|relative_phase_wall_epsilon_keeper_run.log]]: ...

***

Run from this directory (stdlib only, deterministic, no file writes):

| command | terminal line | exit |
|---|---|---|
| `python3 relative_phase_wall_epsilon_keeper.py` | `RPW_EPSILON_KEEPER_OK` | 0 |
| `python3 relative_phase_wall_epsilon_keeper.py --control eps73` | `RPW_EPSILON_KEEPER_CONTROL_DETECTED: eps=2^-73 certificate correctly fails` | 1 |

The keeper is an adoption, not a new grading act: the derivation rule,
the ~1.681 ratio, and the failing control are the root countersign's
(its audits ledger, "Countersign — g0's relative_phase_wall tier-1
booking (pool9 Lot 2)"); this copy makes the avoid-side leg re-runnable
from the corpus after node teardown. Committed logs are provenance
only — re-run before trusting.
