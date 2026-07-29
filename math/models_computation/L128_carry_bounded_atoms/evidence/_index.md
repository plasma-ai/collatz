---
name: models_computation/L128_carry_bounded_atoms/evidence
desc: |
  Machine evidence for L128: the effective-endpoint tables, A/B
  sandwich, certified Nerode chains, and periodic carry law
  rebuilt from claim-local definitions (exact Fractions) and
  verified by pure-integer carry walks — chain points
  re-reached, all 105/820 pair separations re-decided by full-word
  membership, the two-sided Lemma C implication and one-sided
  counterexample, the b-negation identity, four cycle certificates
  with exact exits and sups, and three mutation probes. Quick
  ~0.4 s, full ~23 s.
tags: []
sources: []
created: 2026-07-23T19:20:00Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L128_carry_bounded_atoms/evidence

[[models_computation/L128_carry_bounded_atoms/_index|..]]

[[models_computation/L128_carry_bounded_atoms/evidence/main.py|main.py]]:
Exact integer/Fraction verifier over the rigs (3, +1), (3, -1), (5, +1): the
frame identity between the Fraction f-map walk and the pure-integer carry
recurrence, the per-g-depth effective-endpoint tables rebuilt from scratch
against the recorded decision data, the A/B atom sandwich, Theorem D chains
with every pair re-decided by pure-integer rho walks, Lemmas B, C (with the
refuted one-sided counterexample), E (cycle certificates), and A2, plus
mutation falsifiability. ~0.4 s quick, ~23 s full.

***

Entry point: `main.py` (see the claim page for what each leg
checks and measured runtimes); `util/carry_atoms.py` holds the
builders under test.
