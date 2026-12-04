---
name: theory/g0_cycles/unit_support/L10644_two_pell_calibrations
desc: |
  Complete positive integral classification of the matched and unequal Pell calibration pairs by exact logarithm certificates.
tags: []
sources: []
id: L10644
statement: |
  For positive integers t,R,S, the simultaneous equations
  34R^2-33t^2=1 and 22t^2-21S^2=1 have exactly the solution
  t=R=S=1. The simultaneous equations 1030R^2-21t^2=1 and
  112t^2-111S^2=1 have no positive integer solution.
  These are complete classifications, with no finite search cutoff assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:40:28Z
---

# theory/g0_cycles/unit_support/L10644_two_pell_calibrations

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10644_two_pell_calibrations/_proof|_proof]]: Complete positive integral classification of the matched and unequal Pell calibration pairs by exact logarithm certificates.

[[theory/g0_cycles/unit_support/L10644_two_pell_calibrations/evidence/_index|evidence/]]: Exact rational logarithm bounds, full-unit checks, global index ceilings and complete recurrence intersections for two fixed conic pairs.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
and exact evidence classify all positive integral points of both pairs.
The only external premise is
[[../library/matveev_2000_linear_forms/_index|Matveev's additive real Corollary 2.3]].

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10644_two_pell_calibrations/evidence/main.py

For indices prime to three, the matched fixture also falls under
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|L10642's prescribed-factor separation]].
The independent proof here imposes no prime-to-three index restriction
and also handles the unequal fixture. Neither fixed-curve result supplies
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|uniform separation or actual cycle extraction]].

## Roadmap

Both classifications are complete at author standing; nothing in this statement is open.
