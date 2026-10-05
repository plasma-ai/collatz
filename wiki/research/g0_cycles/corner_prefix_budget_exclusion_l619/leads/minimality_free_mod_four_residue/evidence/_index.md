---
name: research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue/evidence
desc: |
  Evidence for the minimality-free mod-4 residue lead -- main.py checks
  the exact cap inequality 2 t_0 > 3 (D + 1) on the row's literal
  constants, the parity mechanics on every odd x < 2^20 (x == 1 mod 4
  has T(x) even and exact B_2 = 2/3; x == 3 mod 4 has B_2 = 0), and the
  contradiction B_2 = 2/3 > (D+1)/t_0 as exact fractions. Stdlib only,
  exit 0 iff all pass.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue/evidence

[[research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue/_index|..]]

[[research/g0_cycles/corner_prefix_budget_exclusion_l619/leads/minimality_free_mod_four_residue/evidence/main.py|main.py]]: ...

***

Evidence for the minimality-free mod-4 residue lead. `main.py` runs
three exact checks: the cap inequality on the literal corner constants,
the length-2 parity/budget mechanics exhaustively below 2^20, and the
contradiction arithmetic as exact fractions. Expected terminal line:
`RESULT: PASS (3/3 checks)`.
