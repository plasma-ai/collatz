---
name: g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence
desc: |
  Two exact stdlib probes: the exhaustive class/run/head quotient
  audit on all unit cosets at the three base rungs (6,836 orbit
  states, K1-K3 checked exactly), and the exact-power verification
  that the anchor-relative Zone-II radius clears the dimension-2
  inequality's height thresholds on every recorded spine cell.
  main.py pins both recorded verdicts.
tags: []
sources: []
created: 2026-07-31T01:10:00Z
updated: 2026-07-31T01:24:26Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence/main.py|main.py]]: Entry point: runs the quotient audit and the height-threshold
check, both expected PASS; exit 0 only if both reproduce their
recorded verdicts.

***

`main.py` runs the two probes under `util/` and exits 0 only if both
PASS.  Exact integers and Fractions throughout; no floating-point value
decides any verdict; machine tables land under `output/`.

- `util/strata_quotient.py` -- exhausts all six unit cosets at (5,3),
  (8,5), (19,12) (6,836 orbit states): for every smooth-cofactor odd
  head it verifies the exact lift equation, every no-wrap scaled pair,
  consecutive positions, the unique odd initial head, and the
  class-preserving first-wrap cofactor change; then the K1 injectivity,
  K2 reduced-height, and K3 exact-Fraction identities.
- `util/height_threshold_check.py` -- exact power comparisons showing
  the anchor-relative Zone-II radius clears the small-form and
  Evertse-Ferretti large-height thresholds (eps = 1/5, threshold
  max(D^{1/9}, 2^10)) at every recorded target spine cell (19,12)
  through (149,94).
