---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/sign_preflight
desc: |
  The cell-sign preflight for the pin sieve's census cells: exact
  power comparisons 2^1054 < 3^665 and 2^50508 < 3^31867 (so D_8 < 0
  and D_10 < 0 -- the route's Delta > 0 cell fence), the j = 5
  Delta > 0 contrast cell, and the twin-inhabitation re-check at both
  shallow conductors. Deterministic stdlib Python; every comparison
  exact.
tags: []
sources: []
created: 2026-07-30T18:00:19Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/sign_preflight

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/sign_preflight/sign_preflight.json|sign_preflight.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/sign_preflight/sign_preflight.py|sign_preflight.py]]: ...

***

`sign_preflight.py` recomputes the convergents (p_j, q_j) at
j in {5, 8, 10}, decides the sign of D_j = 2^{p_j} - 3^{q_j} by
explicit integer power comparison, records the shallow conductors
|D_4| = 7153 and |D_5| = 420,491,770,248,316,829, and re-runs the twin
inhabitation control (pin classes 4 mod 13 and 17 mod 7153 contain the
realized x_0 = 17). `sign_preflight.json` retains the finite data and
decisive-obstruction statement. The program recomputes the facts behind the
route's cell-sign fence: both originally posed census cells sit on the
Delta < 0 side, so the positive-window comparison there is vacuous for
plus-side realized cycles.

`sign_preflight.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
