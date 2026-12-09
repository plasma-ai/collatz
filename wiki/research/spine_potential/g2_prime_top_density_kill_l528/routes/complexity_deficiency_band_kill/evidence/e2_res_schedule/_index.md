---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/FORMULATION|FORMULATION]]: The pre-registered P2 formulation, fixed before the history search ran -- pins, repair scope (W4 pre-step only), and falsification conditions.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/audit.json|audit.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/audit.py|audit.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/materialize.py|materialize.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/verdict.json|verdict.json]]: ...

***

Contents: `materialize.py` (the recovered generator with the W4-only
pre-step repair and exit-determining assertions on every pin; ~3 min),
`audit.py` (the independent implementation: regenerates the word with
exact Fraction peak comparisons, byte-compares all 200,000 symbols,
re-checks every pin and W1–W6, and runs the legacy W4 miscount (1,96)
as a negative control), `verdict.json` and `audit.json`
(machine-readable records, both runs exit 0 from a clean checkout).
Provenance: the generator was recovered from an audited pre-repair source
that is not part of this repository; the leg carries no dependency on it —
the schedule identity is the computed 200,000-symbol word itself (SHA-256
prefix 72335028, recorded as `schedule_sha256_prefix` in `verdict.json` and
`audit.json`; both programs check that the word equals the tracked
`../e4_res_composition/assets/schedule.bin`), and the repair scope (W4
pre-step only) is stated in FORMULATION. The schedule binary is not committed
here — it is deterministically re-materializable from `materialize.py`. Scope:
word-level countermodel; no fixed realizer; (RES) not settled.

The Python scripts in this subdirectory are archived research probes with
no standalone `main.py` or `# evidence: entry` declaration and are not
invoked by the parent `evidence/main.py` or `collatz evidence`.
