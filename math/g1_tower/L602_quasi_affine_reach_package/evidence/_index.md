---
name: g1_tower/L602_quasi_affine_reach_package/evidence
desc: |
  Four drivers copied runnable from the source lead's evidence:
  Lemmas A-C and Theorem R checked exactly at every anchor of 407
  schedules with R.2 against the raw H1 definition; the exact VW
  threshold chart with integer certificates; the independent census
  implementation producing (3246, 219, 3027, 1464) with the lex-tie
  closure and the doubling probe; and the K=4 brute-force audit.
  main.py runs all four and asserts each all-green closing line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# g1_tower/L602_quasi_affine_reach_package/evidence

[[g1_tower/L602_quasi_affine_reach_package/_index|..]]

[[g1_tower/L602_quasi_affine_reach_package/evidence/audit_k4_reach.py|audit_k4_reach.py]]: Lemmas A-C, Theorem R, and the no-cancellation aggregation
re-implemented independently on fresh K=4 ground — 260 schedules,
145,600 anchors, complete brute-force pd/clearance with exact
quadratic-envelope horizons; 0 mismatches, 0 vanishing orbits with
ell running to 8. Closing line `K4 AUDIT RESULT: GREEN`.

[[g1_tower/L602_quasi_affine_reach_package/evidence/main.py|main.py]]: The aggregating entry point: runs the four drivers, writes each
full text output under output/, and asserts every process exits 0
with its own all-green closing status line. Exit 0 = green.

[[g1_tower/L602_quasi_affine_reach_package/evidence/reach_cell.py|reach_cell.py]]: Lemmas A (score normal form), B (eventually-pd residues), and C
(clearance value) checked exactly at every anchor of 407 schedules
(400 blocks each); Theorem R.2 against the raw H1 definition;
L577(A)'s anchor-only record form re-verified against all-times
records; the exact rho-window enclosures; six mutation controls.

[[g1_tower/L602_quasi_affine_reach_package/evidence/resolve_reach_verify.py|resolve_reach_verify.py]]: The independent census implementation: the (3246, 219, 3027, 1464)
census with its per-K DIV* split 8 / 152 / 3086, the exact rho-window
enclosures, the lex-tie closure (380 schedules, 14,391 anchors, 0
mismatches, condition (ii) binding on 181), and the
presentation-doubling probe (68 tuples).

[[g1_tower/L602_quasi_affine_reach_package/evidence/threshold_chart.py|threshold_chart.py]]: The exact VW threshold chart: rational enclosures for `Gamma(ell,0)`
and `theta_ell` (`ell = 1..12`), the four integer certificates
(`2^65 > 3^41`, `65^3 < 557^2`-style conjugate brackets, `2^19 <
3^12`, `145*133^2 > 1573^2`), and the `ell=6` wall instance.

***

The four drivers are copied runnable, byte-identical, from the source
lead's evidence
(`math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/`),
which also carries the collapse/family battery and the R.1
negative-direction driver that stay with the lead's VW-conditional
material. `main.py` runs all four with each one's standard arguments
(`reach_cell.py --trials 400 --blocks 400`; the others at their
defaults), writes each full text output under `output/`, and asserts
both the exit code and the driver's own all-green closing line — each
driver computes that line from its own checks and prints its failure
form otherwise. Every sweep is finite evidence for the card's
candidate proofs, never a proof of the eventual statements.
