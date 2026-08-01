---
name: spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence
desc: |
  Exact standard-library verification of the finite rooted witnesses,
  count-to-size paths, and the guard-closure obstruction fixtures.
tags: []
sources: []
created: 2026-07-31T07:59:34Z
updated: 2026-07-31T23:43:02Z
---

# spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence/certificates.json|certificates.json]]: the six exact witness certificates (seed, threshold, anchors, root split).

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence/freeze.py|freeze.py]]: checks the width identity, the freeze hypotheses and their absorbing persistence, the frozen constants, and the exact pigeonhole comparison; four firing controls.

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence/main.py|main.py]]: the exact finite checker for the certificates, rooted paths, affine identities, and obstruction fixtures.

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence/witness_check.py|witness_check.py]]: ...

***

`main.py` has no required arguments and recomputes every finite assertion from
`certificates.json`.  It uses exact Python integers and exits nonzero on the
first false declaration.  Expected runtime is under one second.
