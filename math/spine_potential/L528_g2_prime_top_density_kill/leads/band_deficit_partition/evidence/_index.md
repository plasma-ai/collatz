---
name: spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence
desc: |
  Exact stdlib-only drivers for the band-deficit transfer and the pd-shadow
  dichotomy. pd_shadow_driver.py is the dichotomy's battery: THEOREM A's
  forward pd shadow cap on 40 random block words, on actual T-orbits of the
  integers 3..399, on the bounded-run family and on the sparse witness;
  THEOREM B's hat_delta escape and N1(1) vacuity on random bounded-run corner
  words at max run 3, 5 and 8; THEOREM C on a 600-block family member with its
  1050-bit least prefix realizer run forward under T and its pd inventory read
  from the actual orbit; THEOREM D's gap threshold at every super-critical
  window of the staged sparse witness (measured gaps 12, 27, 51, 93, 168
  against thresholds 1.5, 13.5, 34.5, 73.5, 144.0), together with the witness's
  NT, ledger and H2_3 certificates; and THEOREM E's exact z = x+1 block
  recursion on 120 anchors of an actual realizer prefix. Five mutation controls
  rebuild the object and each breaks a named predicate: the +1 deposit deleted
  from the z recursion, the cap slope 2/3 lowered to 1/2, the cap started from
  non-pd times, THEOREM B without its bounded-run hypothesis, and the sparse
  witness's filler shortened below the (3/2) shadow threshold.
  band_deficit_driver.py is the transfer's battery, adopted from the 138.1
  ATTACK: 510 exhaustive binary codes, 3,586 block-prefixes, 67,319
  exit-determining checks and 3/3 mutation controls, comparing the block carry
  against a letter-stepped carry, certifying A1 and Phi at each prefix, running
  each least prefix realizer forward under T with a parity-word match, and
  confirming eventual N1 vacuity. sparse_subcritical_driver.py is THEOREM S's
  battery: the sparse sub-critical witness (insertion runs R_i = 8..36 into
  (2,1) filler grown until floor(rho) >= 2 R_i; 362 blocks, word length 1246)
  checked for its NT and ledger certificates, H2_3 cofinality, hat_delta >= 1
  at every window past J0 = 24 with insertion margins 8..99 strictly growing,
  N1(1) vacuity insertions included, THEOREM A, a depth-<=3 pd time per stage
  filler, straddling depth-<=3 pd gaps 14..74 against thresholds
  (3/2)(R_i - 3), the transfer identity by a bit_length and a 200-digit
  Decimal route independently, and a realization block on the actual 1243-bit
  least prefix realizer (parity and depth equality positionwise, identical pd
  inventory, MASTER, the closed-form block map anchor-by-anchor with strict
  growth, A1 exact, Phi strictly increasing); three mutation controls rebuild
  the object and each breaks a named predicate: the 2R growth margin starved
  to R/2, runs capped at V = 3, and the +1 deposit deleted from the carry.
  Each driver takes its output-report path as an argument and is
  exit-determining in the content sense; all three state that their scope is
  finite identity and prefix checks only, with no L528 conclusion.
tags: []
sources: []
created: 2026-07-31T21:33:32Z
updated: 2026-07-31T22:16:15Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/band_deficit_driver.py|band_deficit_driver.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/band_deficit_report.json|band_deficit_report.json]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/pd_shadow_driver.py|pd_shadow_driver.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/pd_shadow_report.json|pd_shadow_report.json]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/sparse_subcritical_driver.py|sparse_subcritical_driver.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/band_deficit_partition/evidence/sparse_subcritical_report.json|sparse_subcritical_report.json]]: ...

***

Run from the worktree root, with any Python 3.13 interpreter (no third-party
dependencies):

    python <path>/pd_shadow_driver.py <out>/pd_shadow_report.json
    python <path>/band_deficit_driver.py <out>/band_deficit_report.json
    python <path>/sparse_subcritical_driver.py <out>/sparse_subcritical_report.json

Committed reports carry zero evidentiary weight; all three drivers are
deterministic and their reports are byte-reproducible across runs and
environments.
