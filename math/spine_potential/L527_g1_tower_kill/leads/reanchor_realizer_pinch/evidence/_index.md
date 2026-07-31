---
name: spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence
desc: |
  Exact stdlib-only drivers for the re-anchor/realizer pinch package.
  composition_driver.py is THEOREM P's seam battery (44,131 cylinder
  identities, 44,131 alignment congruences, 515,085 pointwise height/carry
  checks, 515,085 localized virtual-lock checks over seeds 1..1023, all
  sign decisions integer power comparisons) with both
  composition-essentiality mutations rebuilt and failing named predicates.
  mu_sharpness_driver.py builds the greedy cascade per L (up to 100,000),
  recomputes depths/scores/pd from the word, and certifies the exact
  telescoping identity and q/L -> 3/2 (THEOREM L3). c_star_balance.py
  certifies the 40-digit balance identity log3(mu) = c_* (LEMMA L4).
  least_realizer_driver.py computes least prefix-realizers of the cascade
  exactly and audits each by running T forward with parity-word match.
  tower_driver.py builds the 9-block cascade tower w* (word length
  40,302), verifies the pd inventory positionwise by suffix maxima from
  the word itself, the H1 depth floors, the strictly diverging lock
  margins, the block-end prefix-realizers, and the kappa-deleted mutant
  failing the named depth-floor predicate with an explicit witness
  (THEOREM T). Each driver takes its output-report path as argument and
  is exit-determining in the content sense.
tags: []
sources: []
created: 2026-07-31T13:20:00Z
updated: 2026-07-31T13:33:49Z
---

# spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/c_star_balance.py|c_star_balance.py]]: LEMMA L4 balance identity to 40 digits.

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/composition_driver.py|composition_driver.py]]: THEOREM P seam battery + both essentiality mutations.

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/composition_report.json|composition_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/least_realizer_driver.py|least_realizer_driver.py]]: least prefix-realizers, forward-orbit audited.

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/least_realizer_report.json|least_realizer_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/mu_sharpness_driver.py|mu_sharpness_driver.py]]: THEOREM L3 cascade, admissibility recomputed from the word.

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/mu_sharpness_report.json|mu_sharpness_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/tower_driver.py|tower_driver.py]]: THEOREM T tower, pd inventory from the word, kappa mutant.

[[spine_potential/L527_g1_tower_kill/leads/reanchor_realizer_pinch/evidence/tower_report.json|tower_report.json]]: ...

***
