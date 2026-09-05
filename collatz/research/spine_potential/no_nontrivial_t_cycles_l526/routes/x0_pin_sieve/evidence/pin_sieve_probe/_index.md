---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe
desc: |
  Exact integer re-derivation of the pin-sieve demos: the j = 5
  empty-candidate demo through D_4 = -7153, the twin-consistency
  control (realized x_0 = 17 inhabits its window), and the bounded
  executable witnesses for the nonautonomy obstruction.
tags: []
sources: []
created: 2026-07-30T07:40:10Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe/SHA256SUMS.txt|SHA256SUMS.txt]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe/probe.py|probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/pin_sieve_probe/result.json|result.json]]: ...

***

`probe.py` (stdlib Python, exact integer arithmetic throughout)
re-derives the route's demos: at j = 5 through D_4 = -7153, the pin
class rho_5 · D_5^(-1) ≡ 4541 (mod 7153) against the window
(0, 2173] — candidate set exactly empty; the twin control (rho = 2363
= 17·139): pin classes 4 (mod 13) and 17 (mod 7153) both consistent
with the realized x_0 = 17, which inhabits its window. Also carries
the bounded executable witnesses (periods 1..64) accompanying the
route entry's all-period proof that finite range does not imply
eventual periodicity — the nonautonomy obstruction to any finite-orbit
uniformity shortcut. Receipts: `result.json`, hashes in
`SHA256SUMS.txt`. Deterministic; floats never decide a verdict.
