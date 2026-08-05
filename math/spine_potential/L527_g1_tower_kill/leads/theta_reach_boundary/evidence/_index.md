---
name: spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence
desc: |
  Seven drivers, eight runs, four independent implementations: the
  collapse/family battery at two 2-adic precisions; the exact VW
  threshold chart; Lemmas A-C and Theorem R at every anchor of 407
  schedules; R.1's negative direction via the exact carry recursion;
  the no-cancellation sweep; the independent census with lex-tie
  closure and doubling probe; and the fourth-seat K=4 brute-force
  audit. main.py aggregates and asserts every all-green closing line
  (exit 0 = green).
tags: []
sources: []
created: 2026-07-31T12:05:00Z
updated: 2026-07-31T12:05:00Z
---

# spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/audit_k4_reach.py|audit_k4_reach.py]]: The fourth-seat adversarial audit: Lemmas A-C, Theorem R, and the
no-cancellation aggregation re-implemented independently on fresh K=4
ground — 260 schedules, 145,600 anchors, complete brute-force
pd/clearance with exact quadratic-envelope horizons; 0 mismatches, 0
vanishing orbits with ell running to 8. Closing line
`K4 AUDIT RESULT: GREEN`.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/div_negative.py|div_negative.py]]: Theorem R.1's negative direction, exact: the carry recursion
`u <- 3^d 2^{-d-g} u + (1 - 2^{-g})` on denominator-dominant
schedules (bounded `y_N`, DIV* fails) against numerator-dominant ones
(unbounded), in exact rationals — the denominator-dominant chart row
is EMPTY.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/main.py|main.py]]: The aggregating entry point: runs the seven drivers (eight runs, the
collapse battery at both precisions), writes each full text output
under output/, and asserts every process exits 0 with its own
all-green closing status line. Exit 0 = green.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/no_cancellation_proof.py|no_cancellation_proof.py]]: The no-cancellation theorem's two structural steps swept exhaustively
over `K <= 3`, slopes 0..3, intercepts 1..3 — 2,958,876 schedules, 0
orbit-span violations, 0 repeated 3-adic valuations inside a level, 0
vanishing aggregated orbits.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/qreach_check.py|qreach_check.py]]: The collapse identity (three-way agreement of the per-one, per-node,
and collapsed 2-adic sums), the two exhibited families' DIV*/H1/
threshold legs, and the built-in mutation controls, run at 768- and
1024-bit 2-adic precision.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/reach_cell.py|reach_cell.py]]: Lemmas A (score normal form), B (eventually-pd residues), and C
(clearance value) checked exactly at every anchor of 407 schedules
(400 blocks each); Theorem R.2 against the raw H1 definition;
L577(A)'s anchor-only record form re-verified against all-times
records; the exact rho-window enclosures; six mutation controls.

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/resolve_reach_verify.py|resolve_reach_verify.py]]: The independent census implementation: the (3246, 219, 3027, 1464)
census with its per-K DIV* split 8 / 152 / 3086, the exact rho-window
enclosures, the lex-tie closure (380 schedules, 14,391 anchors, 0
mismatches, condition (ii) binding on 181), and the
presentation-doubling probe (68 tuples).

[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/threshold_chart.py|threshold_chart.py]]: The exact VW threshold chart: rational enclosures for `Gamma(ell,0)`
and `theta_ell` (`ell = 1..12`), the four integer certificates
(`2^65 > 3^41`, `65^3 < 557^2`-style conjugate brackets, `2^19 <
3^12`, `145*133^2 > 1573^2`), and the `ell=6` wall instance.

***

Every decisive check is exact — integer or rational comparisons, with
high-precision 2-adic arithmetic confined to the collapse battery. The
census, reach-cell, and fourth-seat K=4 legs are independent
implementations of the same claims, so their agreement is a cross-check
rather than a replay; main.py is the single aggregating entry point.
