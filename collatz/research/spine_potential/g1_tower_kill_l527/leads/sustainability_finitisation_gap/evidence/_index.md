---
name: research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence
desc: |
  The R-A pd-sparsity check (record ledger exact on 14,727 maximal
  stretches, depth-supply cap, assembled sparsity law at V in
  {1,2,4,8}, coefficient control firing everywhere), the independent
  SUST recomputation (exact Δ identity, exhaustive pd/clock-horizon
  table B = 1..16), and the FS-escape instrument battery (the
  transfer-law probe of record, an independent audit, and two
  re-derivations on disjoint bands), run by a thin exit-0 driver.
tags: []
sources: []
created: 2026-07-30T05:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/indep_sust.py|indep_sust.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/independent_check.py|independent_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/pd_sparsity_check.py|pd_sparsity_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/rational_germ_probe.py|rational_germ_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/resolve_independent_verification.py|resolve_independent_verification.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitisation_gap/evidence/transfer_law_audit.py|transfer_law_audit.py]]: ...

***

`main.py` runs every check in this directory (`python3 main.py`, exact
arithmetic throughout, under ten seconds) and exits 0 iff all pass.
The probe and audit JSONs are written to a temporary directory — no
committed output is read back, per the evidence contract.
The executed counts, pinned:

- `pd_sparsity_check.py` (default: odd seeds `≤ 20,000`) — 14,727
  record-ledger identities EXACT with 0 fails and the coefficient
  `5 → 4` control firing on all 14,727; 14,727 depth-supply caps, 0
  fails; the assembled sparsity law 0 fails at every
  `V ∈ {1, 2, 4, 8}` with stretch counts 14,727 / 12,068 / 7,993 /
  263, max stretch `s = 8` at `V = 1`, and minimum integer slack 7–8
  across all `V`. Prints `"result": "PASS"`.
- `indep_sust.py` (default: `--b-max 16`) — 5,640 exact Δ-identity
  checks on seeds 1–199 (`Δ_n(k) = (3^{O_k} + C_k)/2^k` and
  `Δ_n(k) ≤ x_k ≤ n·Δ_n(k)`, zero mismatches enforced by the checks
  themselves), and the exhaustive pd/clock-horizon table over all odd
  seeds below `2^16`, whose pd sequence is
  `0, 0, 0, 0, 3, 3, 3, 3, 3, 4, 4, 7, 7, 7, 10, 10` — the record's
  first sixteen entries exactly.
- the FS-escape instrument battery — `rational_germ_probe.py` (run at
  `--seed-max 100000 --flat-max 1000`; prints
  `PASS rational_germ_probe` with `hops=50000`, all mutation controls
  firing), `transfer_law_audit.py` (prints
  `PASS transfer_law_audit`), `independent_check.py` (prints
  `VERDICT: ALL INDEPENDENT CHECKS PASS`; the driver additionally
  verifies its failure list is empty, since the check reports rather
  than exits), and `resolve_independent_verification.py` (prints
  `VERDICT: PASS resolve_independent_verification`; eleven registered
  mutations, every one firing).

Scope, stated honestly: every enumerated orbit reaches 1, so these
runs establish nothing about a divergent orbit and cannot bear on (S)
— see the parent page's calibration notes. The known seeding defect of
`indep_sust.py` (the terminal anchor of the `1 ↔ 2` tail reports
`Q = 0` rather than `1`) is carried on the parent page; it does not
affect the horizon table, and the check is preserved as recorded
rather than silently patched.
