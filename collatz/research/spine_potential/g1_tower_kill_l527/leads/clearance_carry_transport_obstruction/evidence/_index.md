---
name: research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/evidence
desc: |
  Two checkers and an aggregating driver: the primary exact transport
  checker ((T)/(A)/(H)/(H*) on real and synthetic prefixes with the
  exact constant certificates) and a structurally independent
  direct-T audit, each carrying dropped-injection and dropped-(2^g−1)
  mutation controls and exact-count pins on every displayed result;
  main.py runs both into the output directory and exits 0 only if
  both exit 0 and write top-level status PASS (parsed from each leg's
  JSON result, never substring-matched).
tags: []
sources: []
created: 2026-07-31T09:02:33Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/evidence/compatibility_transport_check.py|compatibility_transport_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/evidence/independent_transport_audit.py|independent_transport_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_carry_transport_obstruction/evidence/main.py|main.py]]: ...

***

The two legs prove the same transport by disjoint routes: the primary
checker walks the recurrence forms (T)/(A)/(H)/(H*) while the audit
re-derives every quantity by direct T iteration with no shared code, so
their agreement guards against a common bug. Both decide every verdict in
exact integer or Fraction arithmetic and carry mutation controls that must
fire for a run to count as green; main.py aggregates the two verdicts.
