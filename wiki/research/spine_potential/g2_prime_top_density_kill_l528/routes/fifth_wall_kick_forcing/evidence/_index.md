---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence
desc: |
  The exact identity suite for the fifth wall and the kicked
  contraction (verify_core.py: identities I1-I7 plus the NO-arm
  exhibits, 9,287 checks), and the fourth-dead-shape suite:
  echo_regular_class_death.py (39,147 checks),
  convergent_state_death.py (10,734 checks), nw_escape_ledger.py
  (154,477 checks) and nw_echo_battery_settlement.py (534,488
  checks, a third renewal-law implementation). Stdlib
  integers/fractions only; every leg exits 0 from this directory.
tags: []
sources: []
created: 2026-08-01T06:45:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/convergent_state_death.py|convergent_state_death.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/echo_regular_class_death.py|echo_regular_class_death.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/nw_echo_battery_settlement.py|nw_echo_battery_settlement.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/nw_escape_ledger.py|nw_escape_ledger.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/verify_core.py|verify_core.py]]: ...

***

- `verify_core.py` — the identity suite (I1–I7) and NO-arm exhibits
  (E3/E5/E6): 9287 exact checks; stdlib, exact integers/fractions;
  seconds. The I4 leg carries the fifth wall; the I1/I2 legs carry
  the kicked-contraction coordinates; E5/E6 are the falsification
  battery any candidate monovariant runs first.
- `echo_regular_class_death.py` — the fourth dead shape's primary
  driver: 39,147 exact checks over all 510 depth words of lengths
  1–8, an order-8 de Bruijn germ, the exact affine nullspace, five
  steering witnesses, ghost vanishing, the minus-twin fixed point,
  and mutation teeth (~268 checks are non-discriminating: 263
  tautological ghost, 5 vacuous steering — the count is honest only
  with that noted). Run: `python3 echo_regular_class_death.py
  output/echo_regular_class_death.json`.
- `convergent_state_death.py` — independent verification reaching
  where the primary driver does not: the eigen rows `(5,4,−1)` and
  `(19,8,−11)` DERIVED from the transition law rather than
  hard-coded; real integer germs with nonempty pinned segments
  (`z₀ = 7782396`; `z₀ = 73392401154044`, 16 blocks); total variation
  as telescoping equality. 10,734 exact checks. Run:
  `python3 convergent_state_death.py output/convergent_state_death.json`.
- `nw_escape_ledger.py` — the escape ledger behind the residual
  table: the odd-part law (`×3^d` per block within a run), the switch
  relation `w_3 = 11w_2 + 36`, the full valuation dictionary, the
  escape table on a real germ. 154,477 exact checks. Run:
  `python3 nw_escape_ledger.py output/nw_escape_ledger.json`.
- `nw_echo_battery_settlement.py` — the settled battery legs (the
  steering witness realized by literal T-iteration; the minus-lane
  deposit recursion run 64 blocks; the mutation-controlled ghost
  pair) plus the master-ledger/I4/q/S/P walk on the two named
  real-germ witnesses and a third independent implementation of the
  renewal laws R23/R32 with the exact two-condition continuation iff.
  534,488 exact checks. Run: `python3 nw_echo_battery_settlement.py
  output/nw_echo_battery_settlement.json`.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
