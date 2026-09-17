---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence
desc: |
  Evidence for the x0-pin sieve route: the exact first-level demo
  (empty candidate set at j = 5 through D_4 = -7153) and the
  twin-consistency control, the executable witness record for the
  nonautonomy obstruction to any finite-orbit uniformity shortcut, the
  cell-sign preflight fixing the Delta > 0 cell fence, and the
  Delta > 0 non-adjacent area-3 census (preflighted cells, exact
  tallies, survivor tables, independent reproductions).
tags: []
sources: []
created: 2026-07-30T06:39:32Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/_index|delta_positive_census/]]: The Delta > 0 non-adjacent area-3 census: preflight.py/json (exact
cell-sign preflight over j in {5, 7, 9, 11}; j = 9, 11 above the
cap, preflight only); census.cpp (exact modular enumeration at
(5, 4) and (7, 5) with definition-first rebuild checks);
postprocess.py (exact reconstruction of every survivor and equality
test); semantic_reference.py (independent exhaustive reproduction);
census.json (tallies); survivors_j5.tsv + survivor_structure.json.
Floats never decide.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe/_index|pin_sieve_probe/]]: Exact integer re-derivation of the pin-sieve demos: the j = 5
empty-candidate demo through D_4 = -7153, the twin-consistency
control (realized x_0 = 17 inhabits its window), and the bounded
executable witnesses for the nonautonomy obstruction.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/sign_preflight/_index|sign_preflight/]]: The cell-sign preflight for the pin sieve's census cells: exact
power comparisons 2^1054 < 3^665 and 2^50508 < 3^31867 (so D_8 < 0
and D_10 < 0 -- the route's Delta > 0 cell fence), the j = 5
Delta > 0 contrast cell, and the twin-inhabitation re-check at both
shallow conductors. Deterministic stdlib Python; every comparison
exact.

***

`pin_sieve_probe/` -- exact integer re-derivation, stdlib Python
(`probe.py`; receipts `result.json` under its `--out` directory): the
j = 5 demo (pin class 4541 mod 7153 vs window (0, 2173], candidate set
empty), the twin control (classes 4 mod 13 and 17 mod 7153; realized
x_0 = 17 inhabits its window), and the bounded executable witnesses
(periods 1..64) accompanying the nonautonomy obstruction's all-period
proof in the route entry. Deterministic; every verdict comparison is
exact integer arithmetic.

`sign_preflight/` -- the cell-sign preflight (`sign_preflight.py`;
receipts `sign_preflight.json`, stdout): exact power comparisons
showing 2^1054 < 3^665 and 2^50508 < 3^31867, hence D_8 < 0 and
D_10 < 0 (the entry's cell-sign fence), the j = 5 Delta > 0 contrast
cell, and the twin-inhabitation re-check at both shallow conductors.
