---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence
desc: |
  Exact drivers for the TM seed-transcendence route: main.py (the
  16-check seed-identity driver at 2^700 with mutation teeth),
  padic_mahler_instance.py (the [W1]-[W10] instance suite, 26 exact
  checks), the retained probe legs (seed-convention bridge, corner
  collapse, series-definition witness, two finite-shadow audits), the
  all-k corner proof and same-function criterion memos (byte-exact),
  and run_suite.py — the byte-stable re-run of the five probe legs.
  Exit 0 on every driver is the pass.
tags: []
sources: []
created: 2026-08-01T04:27:20Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/corner_collapse.py|corner_collapse.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/corner_deepening_proof.txt|corner_deepening_proof.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/deepening_audit.py|deepening_audit.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/generalization_audit.py|generalization_audit.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/padic_mahler_instance.py|padic_mahler_instance.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/run_suite.py|run_suite.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/same_function_generalization.txt|same_function_generalization.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/seed_convention_probe.py|seed_convention_probe.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tm_code_seed_transcendence/evidence/series_definition_check.py|series_definition_check.py]]: ...

***

- `main.py` — the seed-identity driver (16 exact checks; stdlib,
  exact integers/fractions; seconds).
- `padic_mahler_instance.py` — the instance suite ([W1]–[W10]; 26
  exact checks; stdlib; seconds to minutes).
- `run_suite.py` — re-runs the five probe legs below from temp
  copies under the repo's git-excluded `tmp/` (keeps this directory
  byte-stable) and asserts the verdict fields the route page quotes.
- `seed_convention_probe.py` — the convention bridge: re-runs both
  drivers from isolated copies, then compares four independent
  original-`x` seed constructions at 220 blocks mod `2^700`; asserts
  the typed identity `ν = n*` and the exact falsity (gap 1) of the
  literal `ν = n* − 1` phrase.
- `corner_collapse.py` — the corner instance `μ = 256/243`: reduced
  denominator `13·(3^{5·2^{k−1}} + 2^{8·2^{k−1}})`, one-level
  polynomial collapse, error valuation `8·2^k`, height margins, all
  exact for `k ≤ 10`.
- `series_definition_check.py` — the degree-3 witness separating the
  0/1 TM power series `F` (driver object,
  `F = (1−z)F(z²) + z/(1−z²)`) from the product-form series `G`
  (`G = z + (1−z)G(z²)`; `G = 2F − z/(1−z)`).
- `deepening_audit.py` — independent finite-shadow re-check of the
  all-k corner proof's identities through `k = 12`.
- `generalization_audit.py` — finite audit of the same-function
  point criterion on four above-threshold points plus two
  below-threshold controls, `k ≤ 10`.
- `corner_deepening_proof.txt` — the all-k corner candidate proof
  (byte-exact memo; author-produced, adversarial audit owed).
- `same_function_generalization.txt` — the `2^{2r} > 3^s` point
  criterion candidate proof (byte-exact memo; author-produced,
  adversarial audit owed).
