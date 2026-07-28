---
name: wall/wallb/d2_d3/L301_horizon_non_closure/leads/jumpx1_read_vector_classes/evidence
desc: |
  Probe for the JUMP_X1 constancy-class lead: forward simulation of
  the tracked map through L301's own evidence module at every t in
  [8, 100], the LTE closed forms to j <= 200, the class partition,
  maximality, and the odd-t-only literal in the tracked gate. Exit 0
  = green; runtime well under 10 s.
tags: []
sources: []
created: 2026-07-27T12:21:19Z
updated: 2026-07-27T12:21:19Z
---

# wall/wallb/d2_d3/L301_horizon_non_closure/leads/jumpx1_read_vector_classes/evidence

[[wall/wallb/d2_d3/L301_horizon_non_closure/leads/jumpx1_read_vector_classes/_index|..]]

[[wall/wallb/d2_d3/L301_horizon_non_closure/leads/jumpx1_read_vector_classes/evidence/main.py|main.py]]: The
probe entry point: named checks for the closed form, the LTE
identities, the C(eps, v) partition and maximality, and the
odd-t-only literal; writes a structured class table to output/.

***

The lead's runnable probe, under the standard evidence contract:
deterministic, states what it checks, exit 0 = green. It consumes L301's
own tracked evidence module (`window_profile`, the family constructors) by
runtime import — cite-never-copy custody — and exercises every depth
`t in [8, 100]` rather than the all-odd tracked grid, which is exactly
where the odd-t-only literal becomes visible.
