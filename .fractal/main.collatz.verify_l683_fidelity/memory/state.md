---
name: state
desc: Durable L683 whole-statement fidelity findings and rerun surfaces.
tags: []
sources: []
created: 2026-07-31T18:55:28Z
updated: 2026-07-31T18:55:28Z
---

# state

At frozen commit `7840f2ce30cbd07cdf88029c005e29590e612c18`,
`Collatz.L683.claim` faithfully renders the complete L683 ledger proposition:
every positive actual shortcut orbit tending to infinity has summable
reciprocals both over all odd actual-orbit times and over all actual-orbit
times. The map, quantifier order, divergence convention, two conjuncts, and
scope exclusions are exact. The adjudication is `fidelity-confirmed`; the
report asserts no tier consequence.

The decisive non-vacuity facts are the equivalence
`ℕ ≃ OddTOrbitTime n` for each positive `n` and positivity of every iterate,
which respectively exclude an empty/finite odd-time domain and inverse-at-zero
collapse. The proposition remains logically conditional if no divergent orbit
exists, exactly as the ledger discloses.

The author correspondence has four non-material record defects: its ledger
line locator is one line stale at the freeze; one external transcription lacks
a frozen locator; its advertised attack-driver rerun is not included in the
permitted record; and its historical review probe is likewise unavailable.
Exact locations and repair shapes are in `REPORT.md` named check 6.

The runnable destructive checker, Lean transcription/vacuity probe, and their
printed outputs remain under `tmp/execute/`; `RECORD.md` points to the complete
report and rerun section.
