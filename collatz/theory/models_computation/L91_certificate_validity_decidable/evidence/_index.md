---
name: theory/models_computation/L91_certificate_validity_decidable/evidence
desc: |
  Machine evidence for L91: part (i)'s exact inputs (ties, the
  t(a) inequalities, exact Bernoulli, Nerode witness pairs), the
  decision procedure against the fixed battery (the m = 3 vs m = 5
  verdict flip, valid-word tries, near-critical convergent cycles,
  the q - 1 boundary, the 95-length pump), dual-decider seeded
  fuzz with witness re-verification and exact-length sweeps, and
  mutation-falsifiability legs. Exact integer arithmetic; quick
  ~0.1 s, full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T17:14:29Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L91_certificate_validity_decidable/evidence

[[theory/models_computation/L91_certificate_validity_decidable/_index|..]]

[[theory/models_computation/L91_certificate_validity_decidable/evidence/main.py|main.py]]: ...

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/nfa_validity.py` holds the
NFA machinery — the decision procedure, the independent
simple-cycle decider, and the exact-length language sweep.
