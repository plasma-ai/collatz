---
name: g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence
desc: |
  Exact stdlib probes: the exhaustive class/run/head quotient audit
  on all unit cosets at the three base rungs (6,836 orbit states,
  K1-K3 checked exactly) and the height-threshold verification run
  by main.py, beside standalone regenerate-on-demand batteries --
  the (19,12) anchor/lemma/no-smooth spot checks and the
  coverage-diameter and head-attribution probe pair with their
  byte-copied certified engines.  main.py pins the two recorded
  verdicts it runs.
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
- `util/spot_19_12.py` -- standalone exact spot battery at (19,12)
  (full dlog table, P = 1705): certifies the order, the anchor
  inventory (36/12/36/12 on the four cosets), the recorded Zone-II
  head zone distances {22, 27, 22, 22}, the anchor-origin lemma
  against every (head, anchor) pair (zero violations), the exhaustive
  beta <= 40 no-smooth-presentation result on all four heads, and the
  non-anchor-origin i = 1 witnesses.  Regenerate-on-demand; not run by
  main.py.
- `util/q2_probes/` -- the coverage/attribution probe pair (standalone,
  regenerate-on-demand, minutes to tens of minutes): 
  `coverage_diameter_probe.py` (+ its independent
  `coverage_diameter_verify.py` and the byte-copied certified
  `quotient_engine.py`) computes the anchored-coset coverage profile
  and exact symmetric Cayley diameters 4, 5, 3 at (46,29), (65,41),
  (84,53) with the dlog-mutation and (19,12) controls;
  `attribution_probe.py` (+ the byte-copied `membership_engine.py`)
  attributes every recorded Zone-II bad head to a forward-anchor-empty
  coset and the three deep census roots to anchored cosets by
  exhaustive anchor-triple enumeration.  Outputs are never committed.
