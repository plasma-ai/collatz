---
name: spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/evidence
desc: |
  Two checkers and an aggregating driver: the primary exact transport
  checker ((T)/(A)/(H)/(H*) on real and synthetic prefixes with the
  exact constant certificates) and a structurally independent
  direct-T audit, each carrying dropped-injection and dropped-(2^g−1)
  mutation controls; main.py runs both into the output directory and
  exits 0 only if both exit 0 and print status PASS.
tags: []
sources: []
created: 2026-07-31T09:02:33Z
updated: 2026-07-31T09:02:33Z
---

# spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/evidence

[[spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/evidence/compatibility_transport_check.py|compatibility_transport_check.py]]: The primary exact checker: the general transport (T) against real
and synthetic prefixes, the anchor form (A) with its wrap term, the
headroom law (H)/(H*) on real orbits and synthetic hops, and the
exact constant certificates (3^41 < 2^65, the 14/41 depth-strip
coefficients), with dropped-omega_N*2^N, omitted-wrap, and
dropped-(2^g−1) mutation controls, each required to fire. Exact
integer/Fraction arithmetic in every decision; writes
compatibility_transport_results.json.

[[spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/evidence/independent_transport_audit.py|independent_transport_audit.py]]: A structurally independent, refutation-first audit by direct T
iteration: no import of the primary checker, closed-sum block carry
instead of the recurrence, its own dropped-carry and
dropped-(2^g−1) controls, and the coefficient certificate (41/14
versus 120/41, strict gap 1/574). Writes
independent_transport_audit.json.

[[spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/evidence/main.py|main.py]]: Aggregating entry point: runs both checkers into the output
directory, preserves each leg's stdout as a log, and exits 0 only if
both exit 0 and print "status": "PASS".

***
