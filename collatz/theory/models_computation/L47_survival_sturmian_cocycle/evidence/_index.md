---
name: theory/models_computation/L47_survival_sturmian_cocycle/evidence
desc: |
  Machine evidence for L47: the two-sided nu certificate, the
  cocycle with per-level identities, an independent ones-count DP,
  the four-rig semantic class sweep against the actual maps, and
  two mutation-falsifiability legs. Exact integer arithmetic;
  quick ~0.1 s, full ~0.8 s.
tags: []
sources: []
created: 2026-07-23T16:33:05Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L47_survival_sturmian_cocycle/evidence

[[theory/models_computation/L47_survival_sturmian_cocycle/_index|..]]

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/main.py|main.py]]: ...

[[theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/_index|verify/]]: Independent verification records for L47: refutation_review_c031baa02/
holds the fresh-context refutation-charge whole-claim review at subject
revision c031baa02 -- the reviewer's report (verdict refutation-failed on
the whole statement) with its runnable legs and planted-control harness,
and the grade (PASS; the tier-1 acceptance, first in the order L47, L48,
L498, L497, L115) with the grader's check -- the record the card's tier 1
cites.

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
