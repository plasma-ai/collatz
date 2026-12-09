---
name: research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/evidence
desc: |
  The exact-verification script behind the wall's first two engines and
  the forcing menu: mixed-moduli joint-inhabitation constructions,
  odd-side determinism and the mod-3 handoff, the two-hop both-pay
  emptiness on all 125,000 residues m = 7 (mod 8) below 10^6, and the
  counterfamily and creature replays; plus a witness file holding the
  p = 7 no-quench witness, which the script does not replay.
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/evidence/03_congruence_forcing_checks.py|03_congruence_forcing_checks.py]]: ...

***

One script and one witness file; no run log is kept.
03_congruence_forcing_checks.py replays the machine-checkable displays
behind the wall's first two engines and its forcing menu with exact
integers (sections A–H) and ends by printing RESULT GREEN when every
check passes. assets/congruence_witnesses.json stores the census counts
and explicit witnesses, among them the p = 7 consecutive-payment
(no-quench) witness from seed 87, which the script does not recompute.
A fresh rerun of the script, not a stored value, is what carries
evidentiary weight.

`03_congruence_forcing_checks.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
