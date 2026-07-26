---
name: models_computation/L91_certificate_validity_decidable/evidence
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
updated: 2026-07-25T00:56:51Z
---

# models_computation/L91_certificate_validity_decidable/evidence

[[models_computation/L91_certificate_validity_decidable/_index|..]]

[[models_computation/L91_certificate_validity_decidable/evidence/main.py|main.py]]:
Exact-integer verifier (deterministic, fixed fuzz seed, exit 0 =
green, ~0.2 s full / ~0.1 s --quick): part (i)'s inputs (no ties,
the t(a) inequalities, exact Bernoulli, Nerode separation witnesses
to a' <= 45), the decision procedure against a fixed battery
(the (1100)* m = 3 vs m = 5 verdict flip, tries of all valid words
to length 12, near-critical convergent cycles, the q - 1 boundary
chain), the 0^5 (110)* pump whose shortest violation has length
exactly 95, dual-decider fuzz on 2400 seeded random NFAs with
witness re-verification and exact-length sweeps, and mutation legs
(corrupted witnesses rejected, a depth-capped decider caught).

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/nfa_validity.py` holds the
NFA machinery — the decision procedure, the independent
simple-cycle decider, and the exact-length language sweep.
