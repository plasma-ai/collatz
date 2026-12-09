---
name: theory/models_computation/L17_tag_system_equivalence/evidence
desc: |
  Machine evidence for L17: word-by-word inventory falsification
  with phase-overlap consistency, endpoint drift hunt, composition
  against exact T-orbits (halt word, observed checkpoints, exact
  step counts), the charter-bridge interleaving decomposition on
  full orbits, an independent-stepper cross-check on an exhaustive
  word corpus, and mutation falsifiability of the harness.
tags: []
sources: []
created: 2026-07-23T16:29:20Z
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L17_tag_system_equivalence/evidence

[[theory/models_computation/L17_tag_system_equivalence/_index|..]]

[[theory/models_computation/L17_tag_system_equivalence/evidence/main.py|main.py]]: ...

***

Deterministic exact checks of L17: word-by-word inventory falsification, endpoint drift checks (n = 2..5000 full, 2..1500 quick), exact T-orbit composition and charter-bridge interleaving, independent-stepper agreement on an exhaustive word corpus, and mutation controls. From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L17_tag_system_equivalence/evidence/main.py` (or `--quick`); exit 0 = green.
