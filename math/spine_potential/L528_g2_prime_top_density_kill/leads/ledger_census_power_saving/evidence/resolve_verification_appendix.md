---
name: spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/evidence/resolve_verification_appendix
title: RESOLVE verification appendix — 135.1 (for the ledger_census_power_saving lead's evidence)
desc: |
  Verification appendix for the independent resolve_independent.py
  pass: the 138/139 exponent audit as exact integer inequalities, the
  KS-LEDGER absolute bound by an independent closed form, the
  crossing table at two fresh points, the increment identity and
  MASTER by independent code, and the corrected negative-control
  crossover J = 5611. Warrants no tier; a re-run prints ALL PASS and
  exits 0.
tags: []
sources: []
created: 2026-07-31T22:32:12Z
updated: 2026-07-31T22:32:12Z
---

# RESOLVE verification appendix — 135.1 (for the ledger_census_power_saving lead's evidence)

Provenance: detached RESOLVE seat, 135.1, node `main.collatz.g2p`
(Claude Fable 5). Proposed tracked home: beside the staged lead's
`evidence/` as `evidence/resolve_independent.py` +
`evidence/resolve_independent.log` (or folded into the lead's evidence
`_index.md` as a second, independent verification pass). Tier-0 labels;
this appendix warrants no tier and asserts no mint.

## What this pass adds beyond the converge evidence

An independent verifier (`resolve_independent.py`, fresh code, stdlib only,
exact integer/Fraction arithmetic) that re-proves, without reusing any
converge driver logic:

1. **The 138/139 exponent audit** — tilt identity, `q = 139` holds /
   `q = 138` fails as exact integer inequalities, the `139/140`
   conservative route via a rational `e`-bracket (`Σ_{k≤8} 1/k! >
   27182/10000`, `2^10 < (27182/10000)^7`), and all downstream survival
   certificates (`19/20 ≤ 138/139`, `2·277^139 ≥ 278^139`, b1's own
   `2·39^20 ≥ 40^20`, `2·399^200 ≥ 400^200`).
2. **The KS-LEDGER absolute bound by an independent closed form** —
   head `Σ_{j=2..28} j/2 = 405/2` exact; full-sum majorant
   `405/2 + 16r/(1−r)³ = 685045781/2 ≈ 3.4252e8` at `r = 277/278`
   (concordant with the tail-exact 3.4247e8; the filed "≤ 3.43e8" holds
   at both); the `199/200` variant ≤ 1.022e9; an m=5 moment ratio
   certificate.
3. **The crossing table at two fresh points** — `(221/220, 10^6)`:
   447 bits; `(206/205, 10^7)`: 1424 bits — by proxy arithmetic AND true
   big-integer comparison, both matching the recorded chart rows.
4. **The increment identity and MASTER by independent code** — 200 random
   12-block words (exact Fractions) and the seed-27 orbit over 30 blocks.

## One correction this pass contributes (already applied per RULINGS S1)

The negative-control crossover ("the census caps `V_j = 2^j/j²` outright
from J = …") is **J = 5611** at the real exponent — first J with
`(8(J+1)J²)^{139} < 2^J`, with `J = 5610` failing; the converge driver's
`J = 5561` is its floored-exponent variant (`2^{⌊138j/139⌋}`), reproduced
here for the record. The finding (the census kills the control profile
outright) is unaffected.

## Re-run

```sh
<venv-python> resolve_independent.py   # prints ALL PASS, exits 0
```
