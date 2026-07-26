---
name: models_computation/L491_negation_conjugation_transducer/evidence
desc: |
  Machine evidence for L491: conjugation and word equality on
  |x| <= 3000 for all four rigs, the one-step affine identity
  (l <= 10), transducer-vs-arithmetic negation on every input
  (l <= 14), the relation involution as exact set equality (l <= 14,
  both m), the fusion principle two-sided on the live extension
  states (l <= 12) plus a synthetic witness that its converse
  fails, and two mutation-falsifiability probes. Exact integer
  arithmetic; quick ~0.15 s, full ~0.4 s.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-07-23T18:05:00Z
---

# models_computation/L491_negation_conjugation_transducer/evidence

[[models_computation/L491_negation_conjugation_transducer/_index|..]]

[[models_computation/L491_negation_conjugation_transducer/evidence/main.py|main.py]]: Exact
integer checks of the conjugation identity and word equality on
|x| <= 3000 for all four rigs, the affine one-step identity behind
class descent (l <= 10), the 2-state transducer against arithmetic
negation on every input (l <= 14), the relation involution as exact
set equality (l <= 14, both m), the fusion principle two-sided on
the live extension states (l <= 12) with a synthetic witness that
its converse fails, and two mutation legs. Quick ~0.15 s, full
~0.4 s.

***

Entry point: `main.py` (see the claim page for what each leg checks
and measured runtimes); `util/conjugation.py` holds the claim-local
machinery -- the shortcut step, forced words and prefix relations on
classes, extension states, the 2-state transducer table, and the
right-uniqueness test.
