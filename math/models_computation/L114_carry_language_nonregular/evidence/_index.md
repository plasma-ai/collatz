---
name: models_computation/L114_carry_language_nonregular/evidence
desc: |
  Machine evidence for L114: certified fooling families rebuilt
  from the proof's own recursions (exact Fractions) and verified
  by independent pure-integer carry walks — sign-frame pairing at
  all four rigs, semantic endpoint pinning, exact m-power
  denominators, gap placement, full pairwise separation matrices
  at both b signs, a 40-class extension cell, and three
  mutation-falsifiability probes. Quick ~0.1 s, full ~0.4 s.
tags: []
sources: []
created: 2026-07-23T17:11:06Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L114_carry_language_nonregular/evidence

[[models_computation/L114_carry_language_nonregular/_index|..]]

[[models_computation/L114_carry_language_nonregular/evidence/main.py|main.py]]:
Exact-integer fooling-family certification per (m, C) cell: the sign frame and
b-pairing, semantically pinned endpoint orbits with strictly growing
denominator exponents, live gap prefixes, the full pairwise separation matrix,
and three mutation controls.

[[models_computation/L114_carry_language_nonregular/evidence/verify/_index|verify/]]:
Second-route check for L114, preserved from the fresh-context adversarial
verification round: a survival-interval calculus (backward interval recursion,
no BFS) that constructs Nerode separation certificates directly and verifies
every certificate with a raw integer rho walker sharing no code with the
builder. Certifies class floors 27/720/974 at (3, +-1) and 25/214/738 at (5,
+-1) for C = 1/2/4, plus the growth curve, equality probe, and mutation
controls. Exit 0 = green (~65 s).

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/fooling_family.py` holds the
certificate builder under test.
