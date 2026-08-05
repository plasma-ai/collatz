---
name: spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence
desc: |
  Machine evidence for the carry non-stabilisation principle: the
  RESOLVE battery (397,513 exact checks: THEOREM U's seed identity,
  injectivity, U2's peel, W's paperfolding invariants, LEMMA M's
  transport, truncation table, TM square kill); two shared-nothing
  attack drivers (deposit/product identities, Pade order/doubled
  valuation, finite-prefix transport); and the convergence battery
  (seed three ways, Pade data without rationality, shift transport,
  TM-square counter-finding). All drivers exit 0.
tags: []
sources: []
created: 2026-08-01T03:30:00Z
updated: 2026-08-05T02:50:54Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/README|README]]: Section map for the carry non-stabilisation battery —
resolve_battery.py's sections A-H (word cross-definitions, THEOREM
U's three-route seed identity, the injectivity valuation, the U2
peel, THEOREM W invariants, LEMMA M's pullback, the T_pf functional
equation and truncation table, the TM-square kill) — with the run
command and the byte-reproducibility provenance record for the
attack and convergence drivers.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/converge_independent_check.py|converge_independent_check.py]]: Convergence battery (2,656 checks: the seed three ways including raw parity-vector inversion on honest integers, Pade data without the rationality hypothesis, shift transport, controls, and the TM-square counter-finding grounding §5's placement); output `converge_independent_check_report.txt`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/converge_independent_check_report.txt|converge_independent_check_report.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/independent_audit.py|independent_audit.py]]: Attack-side shared-nothing audit driver (14,888 checks: word by substitution, P from coefficient series at distinct bit horizons, separately coded mask-enumeration transport); output `independent_audit_report.txt`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/independent_audit_report.txt|independent_audit_report.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/pade_2adic_bound/_index|pade_2adic_bound/]]: The successor-Pade bar for the 2-adic value T_pf(128/243): main.py
checks the affine transfer to the paperfolding generating function,
proves the corrected 2-adic-only crossing criterion (nonvanishing
via a v_2(r_R) <= 6 certificate), and measures the [d/d] Pade
denominators for d = 1..110 — order conditions, 110/110 valuation
certificates and the best certified height bound. Exact
integer/Fraction; floats only in printed displays.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/resolve_battery.py|resolve_battery.py]]: The main battery, sections A-H (397,513 exact checks); output `resolve_battery_report.txt`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/resolve_battery_report.txt|resolve_battery_report.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/thue_morse_nsp_driver.py|thue_morse_nsp_driver.py]]: Attack-side primary driver (64,530 checks: deposit/product identities mod 2^K, Pade order and doubled valuation, 17,374 finite-prefix transport identities, corner inequalities, three controls); output `thue_morse_nsp_driver_report.txt`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/evidence/thue_morse_nsp_driver_report.txt|thue_morse_nsp_driver_report.txt]]: ...

***

Three independent batteries — RESOLVE, the attack-side drivers and the
convergence checks — rebuild the lead's objects shared-nothing and
cross-check the same seed identities. Committed reports carry zero
evidentiary weight; re-run each driver and require exit 0 on every leg.
