---
name: models_computation/L138_ms_localization_theorem/evidence
desc: |
  Machine evidence for L138: the segment inventory (target T(n),
  one strict row applied last, parity step counts, word/state
  agreement), nextpure totality on the state grid, the full
  construction case analysis (7.5 million steps in full mode), the
  D' E(5) cycle with per-segment strict-row structure, and two
  mutation-falsifiability probes (the D/D' increment swap and a
  flat boundary map). Exact string/integer arithmetic; quick
  ~0.5 s, full ~8 s.
tags: []
sources: []
created: 2026-07-23T17:14:51Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L138_ms_localization_theorem/evidence

[[models_computation/L138_ms_localization_theorem/_index|..]]

[[models_computation/L138_ms_localization_theorem/evidence/main.py|main.py]]:
Single evidence program: segment inventories for both systems, nextpure
totality, the construction's case analysis at scale, the E(5) cycle corollary,
and mutation probes; exit 0 iff all pass.

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/tag.py` holds the word and
state steppers for D and D', derived from the 2-tag rule.
