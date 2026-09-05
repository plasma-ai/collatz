---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/evidence
desc: |
  Two standalone exact spot batteries at (19,12) and (84,53)
  verifying the N5 anchor location, its coefficient law, and the
  recorded lifts; main.py dispatches both and pins the recorded
  lift values.
tags: []
sources: []
created: 2026-07-31T09:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/evidence/main.py|main.py]]: ...

***

`main.py` dispatches the two standalone batteries under `util/` and
pins the recorded verdicts.  Exact stdlib integer arithmetic throughout
the batteries; no floating-point value decides any verdict.

- `util/spot_19_12.py` -- full-dlog-table battery at (19,12): certifies
  ord = 1705, the anchor inventory, the N5 anchor offset t* = 25 with
  value 3279, the exact coefficient law s = -(rho_{j-1} +
  D_{k-1}*floor(rho_j/D_k)), the N2 Wronskian identity, the affine
  decomposition of 2^{t*}, and lift lambda = -361.  (The same battery
  carries the anchor-origin-lemma and no-smooth-presentation spot
  checks recorded on the structured_strata_closure route.)
- `util/spot_84_53.py` -- dlog-free battery at (84,53) from the
  certified factorization: hover-origin cover membership, the one-step
  unwinding identity, the N5 anchor at t* = 147 with its 73-bit odd
  value, lift lambda = -10494 against the exact scale law
  |lambda| ~ 2^{t*}/(D_k D_{k-1}), and the anchored-coset pigeonhole
  counts.
