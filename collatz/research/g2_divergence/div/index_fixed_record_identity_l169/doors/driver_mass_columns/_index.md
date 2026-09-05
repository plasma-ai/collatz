---
name: research/g2_divergence/div/index_fixed_record_identity_l169/doors/driver_mass_columns
desc: |
  Dormant door: extend the mass-scale record landscape (the
  recorded 2^32 Syracuse column) to the 3n-1 and 5x+1 drivers.
  Deliberately not rushed by the source: a 3n-1 mass column needs
  its own stop-set/cycle semantics and an independent crosscheck
  lane. The deep-scan columns already cover the drivers at
  long-word scale and confirm the Syracuse verdict.
tags: []
sources: []
status: dormant
created: 2026-07-24T01:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/index_fixed_record_identity_l169/doors/driver_mass_columns

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/_index|..]]

***

**Status: dormant.**

**The gap.** The recorded exhaustive record landscape (all 2^31 odd
seeds below 2^32, with the matched-length iid calibration lane) is
Syracuse-only. The 3n-1 and 5x+1 driver columns exist at deep-scan
scale (single words of 10^4 to 2.5 x 10^4 letters with matched iid
controls, depths to 40) and confirm the no-generic-collapse verdict
there, but no mass-scale column exists for either.

**Why dormant.** The extension is instrument work with real
semantics to settle first, and the source deliberately did not rush
it: a 3n-1 mass sweep needs its own stop-set and cycle-detection
semantics (orbits end in one of several cycles, not at 1) and an
independent exact-arithmetic crosscheck lane before any verdict is
readable; a 5x+1 mass sweep needs a divergence-budget policy (orbits
grow). Reopen only with a consumer whose claim actually needs
mass-scale driver comparisons -- the deep-scan columns already
answer the qualitative question.
