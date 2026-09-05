---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence
desc: |
  Machine evidence for L330: the run-mass bracket in exact Fractions
  on the four reference orbits, the up-entry lemma exhaustively on
  full blocks, supply-cap arithmetic, crossing and excursion
  identities, the landing-parity sweep, and the hover-kill exponent
  certificates. Exact integer/Fraction arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|..]]

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/_index|verify/]]: Second-route check for L330 from the fresh-context adversarial
round: the ledger recounted at orbit level by a different method
(run detection instead of the primary's crossing loop) on 60
random seeds up to 2^44 -- bracket, crossing identity, excursion
identity, never-skip, the U_j cap, up-entry v/band properties,
and drop parity -- plus an exhaustive band-boundary probe to
j <= 22 (no odd x0 below the band floor ever crosses up).
Exit 0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both modes
cover every check.
