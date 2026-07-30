---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve/evidence
desc: |
  Evidence for the x0-pin sieve route: the exact first-level demo
  (empty candidate set at j = 5 through D_4 = -7153) and the
  twin-consistency control, with the executable witness record for the
  nonautonomy obstruction to any finite-orbit uniformity shortcut.
tags: []
sources: []
created: 2026-07-30T06:39:32Z
updated: 2026-07-30T07:41:42Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve/evidence/pin_sieve_probe/_index|pin_sieve_probe/]]: Exact integer re-derivation of the pin-sieve demos: the j = 5
empty-candidate demo through D_4 = -7153, the twin-consistency
control (realized x_0 = 17 inhabits its window), and the bounded
executable witnesses for the nonautonomy obstruction.

***

`pin_sieve_probe/` -- exact integer re-derivation, stdlib Python
(`probe.py`; receipts `result.json`, hashes `SHA256SUMS.txt`): the j = 5
demo (pin class 4541 mod 7153 vs window (0, 2173], candidate set
empty), the twin control (classes 4 mod 13 and 17 mod 7153; realized
x_0 = 17 inhabits its window), and the bounded executable witnesses
(periods 1..64) accompanying the nonautonomy obstruction's all-period
proof in the route entry. Deterministic; every verdict comparison is
exact integer arithmetic.
