---
name: models_computation/L47_survival_sturmian_cocycle/evidence
desc: |
  Machine evidence for L47: the two-sided nu certificate, the
  cocycle with per-level identities, an independent ones-count DP,
  the four-rig semantic class sweep against the actual maps, and
  two mutation-falsifiability legs. Exact integer arithmetic;
  quick ~0.1 s, full ~0.8 s.
tags: []
sources: []
created: 2026-07-23T16:33:05Z
updated: 2026-07-23T16:45:04Z
---

# models_computation/L47_survival_sturmian_cocycle/evidence

[[models_computation/L47_survival_sturmian_cocycle/_index|..]]

[[models_computation/L47_survival_sturmian_cocycle/evidence/main.py|main.py]]:
Five-leg exact-integer verifier (deterministic, exit 0 = green,
~0.8 s full / ~0.1 s --quick): the two-sided nu certificate for
m in {3, 5} to level 40, the two-matrix cocycle with every per-level
statement-(iv) identity, an independent ones-count DP that must
reproduce the full vectors, the semantic class sweep of all residue
classes mod 2^KSEM under the actual maps for all four rigs, and two
mutation legs (swapped matrix, index-shifted nu) both required to be
detected.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.8 s) checks, in order: the two-sided nu
certificate with the driving-word dichotomy and the
boundary-never-collides equivalence; the cocycle with every per-level
sum, top-entry, and support identity; the independent ones-count DP
against the full excess vectors to k = 40; the semantic class sweep
of all residue classes for the four rigs against the actual maps;
and two mutations (an index-shifted nu; a swapped matrix at one
level), both required to be detected.
