---
name: research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence
desc: |
  Exact standard-library verification of the finite rooted witnesses,
  count-to-size paths, and the guard-closure obstruction fixtures.
tags: []
sources: []
created: 2026-07-31T07:59:34Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence/certificates.json|certificates.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence/freeze.py|freeze.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/evidence/witness_check.py|witness_check.py]]: ...

***

`main.py` has no required arguments and recomputes every finite assertion from
`certificates.json`.  It uses exact Python integers and exits nonzero on the
first false declaration.  Expected runtime is under one second.
