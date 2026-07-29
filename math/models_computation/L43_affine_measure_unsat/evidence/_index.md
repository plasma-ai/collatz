---
name: models_computation/L43_affine_measure_unsat/evidence
desc: |
  Machine evidence for L43: both tables validated against raw word
  simulators, plain (20/9) and mod-2 (44/18) systems decided UNSAT
  for D and D' by exact simplex with independently verified Farkas
  duals, the pinned 7-core with per-deletion SAT witnesses and
  full-mode re-derivation, the mistranslated-core SAT witness, the
  D' plain core {T2' corner, T5' corner} with minimality, and two
  mutation probes. Exact Fraction arithmetic; quick ~0.13 s, full
  ~0.22 s.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L43_affine_measure_unsat/evidence

[[models_computation/L43_affine_measure_unsat/_index|..]]

[[models_computation/L43_affine_measure_unsat/evidence/main.py|main.py]]:
Validates all 14 D and D' table rows against the raw 2-tag simulators, decides
both decrease systems UNSAT with independently verified exact Farkas duals,
certifies the pinned 7-constraint mod-2 core deletion-minimal (each single
deletion SAT with a verified witness) and the mistranslated core SAT, checks
the D' soundness gate with its distinct plain-affine core, and runs the
mutation probes. Exact Fractions on the shared tools harness; `--quick`
~0.13 s, full ~0.22 s.

***

One entry point. main.py validates the tables against the word-level
simulators, decides both certificate classes for D and D' exactly,
verifies every UNSAT with an independently re-checked Farkas dual,
certifies the corrected core (and the SAT of the mistranslated one),
and runs the mutation probes — quick and full modes, exact Fraction
arithmetic throughout; the encoding, simplex, and dual machinery
live in util/affine.py.
