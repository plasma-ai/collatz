---
name: research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/evidence
desc: |
  Exact stdlib-only drivers for the periodic-gap family reach lead:
  periodic_gap_hypotheses.py, THEOREM Y1's 691-check battery (pd
  inventory, clearance form, DIV*, deficit parities) on periodic and
  bounded-aperiodic gaps with a geometric-gap mutation control; and
  independent_check.py, a shared-nothing exact-rational verification
  (206 checks, 0 failures) of the block telescope, the L696
  specialization, grammar existence, and the tower-word section.
  Finite exact-arithmetic support only.
tags: []
sources: []
created: 2026-08-01T02:23:50Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/evidence

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/evidence/independent_check.py|independent_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/evidence/periodic_gap_hypotheses.py|periodic_gap_hypotheses.py]]: ...

***

Run either driver with a scratch report path under the ignored `output/`
directory as its argument; exit 0 = green and the printed report ends
`PASS`:

    python periodic_gap_hypotheses.py output/periodic_gap_hypotheses.txt
    python independent_check.py output/independent_check.txt

No run output is committed; re-run to verify.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
