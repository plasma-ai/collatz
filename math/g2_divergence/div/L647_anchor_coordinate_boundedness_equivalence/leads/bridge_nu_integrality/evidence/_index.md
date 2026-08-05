---
name: g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence
desc: |
  Three exact legs in one driver: the bridge-identity battery on
  all 7,380 block words of length <= 4 (carry weld, odd cylinder
  residue, prefix realization, A1, monotonicity, calibrations); the
  complete 2^14 rep-clock census; and the rung-shadow cargo
  validator (all 376 adopted strict-deadline anchors, abstract
  strictness edges, the corrected carry bound exhaustive through
  length 12).  Beside them, the standalone verify leg for the
  unconditional A1 discharge (524,286 parity words).
tags: []
sources: []
created: 2026-08-01T06:00:00Z
updated: 2026-08-01T11:28:13Z
---

# g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/_index|..]]

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/main.py|main.py]]: Entry point: runs the three legs from util/ and exits 0 only
if every check passes -- the exhaustive 7,380-word bridge-identity
battery (util/probe_02_tif_bridge.py), the complete 2^14 rep-clock
census recomputed from scratch and compared against the adopted record
(util/rep_clock_census.py against assets/rep_clock_results.json), and
the strict-deadline cargo validator (util/rung_shadow_cargo.py against
assets/rung_shadow_deadline_edge.json, with the repaired lemma's
candidate-proof record at assets/rung_shadow_PROOF_AUDIT.md).  Courtesy
transcripts are driver-written on each run and are not committed; the
historical 4,073,007-prefix completeness enumeration is adopted asset
scope, not re-enumerated here.

[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/bridge_nu_integrality/evidence/verify/_index|verify/]]: Standalone exhaustive check of the unconditional A1 discharge (the
negative-lane lemma): all 524,286 nonempty parity words to length
18 with the proof mechanism asserted cell by cell, wide block
families to Gamma ~ 7303, and the B1 corollary on 60,047
real-orbit cells.

***

Three exact legs behind main.py — the bridge-identity battery, the
rep-clock census recomputed from scratch against the adopted record,
and the strict-deadline cargo validator — plus the standalone
verify/ leg exhausting the unconditional A1 discharge. Courtesy
transcripts are driver-written and never committed; the historical
completeness enumeration is adopted asset scope, not re-enumerated
here.
