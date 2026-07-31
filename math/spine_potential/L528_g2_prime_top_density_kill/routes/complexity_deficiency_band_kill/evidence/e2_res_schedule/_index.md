---
name: spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule
desc: |
  The recovered (RES) sawtooth schedule package: repaired
  deterministic materialization at horizon 200,000 (W4 pre-step
  repair only; schedule SHA-256 prefix 72335028, 23 cycles passing
  W1-W6, repaired counts 82 <= 1620 at theta=4 and 196 <= 6480 at
  theta=16) plus an independent audit that regenerates and
  byte-compares the full word. Word-level countermodel only.
tags: []
sources: []
created: 2026-07-30T19:16:11Z
updated: 2026-07-30T19:18:29Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/FORMULATION|FORMULATION]]: The pre-registered P2 formulation, fixed before the history search ran -- pins, repair scope (W4 pre-step only), and falsification conditions.

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/audit.json|audit.json]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/audit.py|audit.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/materialize.py|materialize.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/verdict.json|verdict.json]]: ...

***

Contents: `materialize.py` (the source script recovered byte-exact —
SHA-256 cbe2c2670eb4...81c5 — with the W4-only pre-step repair and
exit-determining assertions on every pin; ~3 min), `audit.py` (the
independent implementation: regenerates the word with exact Fraction
peak comparisons, byte-compares all 200,000 symbols, re-checks every
pin and W1–W6, and runs the legacy W4 miscount (1,96) as a negative
control), `verdict.json` and `audit.json` (machine-readable records,
both runs exit 0). The schedule binary is not committed — it is
deterministically re-materializable from `materialize.py` and pinned
by its SHA-256 prefix 72335028. Scope: word-level countermodel; no
fixed realizer; (RES) not settled.
