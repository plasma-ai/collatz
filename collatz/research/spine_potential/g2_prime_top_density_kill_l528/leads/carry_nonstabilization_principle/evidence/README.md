---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/evidence/README
title: Evidence for carry_nonstabilization_principle
desc: |
  Section map for the carry non-stabilization battery —
  resolve_battery.py's sections A-H (word cross-definitions, THEOREM
  U's three-route seed identity, the injectivity valuation, the U2
  peel, THEOREM W invariants, LEMMA M's pullback, the T_pf functional
  equation and truncation table, the TM-square kill) — with the run
  command and the byte-reproducibility provenance record for the
  attack and convergence drivers.
tags: []
sources: []
created: 2026-08-01T03:22:09Z
updated: 2026-09-17T10:05:17Z
---

# Evidence for carry_nonstabilization_principle

***

`resolve_battery.py` — stdlib-only exact battery (397,513 exit-determining
checks; no float in any assertion; horizons fixed and printed):

- [A] word cross-definitions (paperfolding fold vs recurrences; mu(t) = t)
- [B] THEOREM U three-route seed identity: parity-vector inversion on honest
      integers / THEOREM I.1 ledger / closed form, 14 words x 3 precisions,
      plus (D,m) in {(3,1),(2,2),(4,3)}; periodic + twin + mutation controls
- [C] injectivity valuation v2 = 2 + 7 n0
- [D] THEOREM U2 peel: all n = 3 mod 4, n <= 10^6 excluded (max depth 3)
- [E] THEOREM W invariants: pf squares {1,3,5}, A_K bounds, alternating <= 3
- [F] LEMMA M: mu(pf) squares {1,2,3,6,10} <= 31; exhaustive {0,1}^12
      pullback; demand max qL = 70; V-excess bracket max 83/3; parity scan
      max 35; EJS-type control family
- [G] T_pf functional equation + doubling expansion (mod 2^420); truncation
      height table (deficit -> -infinity); v2(E(alpha^k)) = 1+21k spot-check
- [H] the TM-square kill re-derivation (section 5 spot-check)

Run:  python3 resolve_battery.py report.txt
Output committed beside it: resolve_battery_report.txt (deterministic).

The attack drivers (thue_morse_nsp_driver.py, independent_audit.py) and the
convergence battery (converge_independent_check.py) belong to the same
filing; each is deterministic, writes its report to the path given as its
one positional argument (pass a scratch path), and fails by assertion, so
re-run it and require exit 0. No report is retained.
