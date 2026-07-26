---
name: models_computation/L495_truncated_spectral_ladder/evidence
desc: |
  Machine evidence for L495: per rung, char polys by two independent
  routes, Sturm isolation, primitivity at every rung with a
  minimality guard, strict envelope via zero Sturm count above R,
  strict rung monotonicity by interval refinement to separation with
  a reversed-order guard, the per-rung m = 3 vs m = 5 gap by exact
  interval powers with an exponent-swap guard, the one-ladder
  slope-only check at 1/2, placement rows with a swap guard, and a
  letter-swap mutation leg. Quick ~0.15 s, full ~31 s.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-07-25T01:20:50Z
---

# models_computation/L495_truncated_spectral_ladder/evidence

[[models_computation/L495_truncated_spectral_ladder/_index|..]]

[[models_computation/L495_truncated_spectral_ladder/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.15 s, full ~31 s): per rung, char polys by
two independent routes, Sturm isolation of r_E, primitivity with a minimality
guard, the strict envelope r_E < R(p,q) by a zero Sturm count above R, strict
rung monotonicity by interval refinement to separation with a reversed-order
guard, and the m = 3 vs m = 5 gap by exact 7th/65th-power comparison with an
exponent-swap guard, plus the slope-only 1/2 rung, the true-word placement rows
with swap guard, and a letter-swap mutation leg.

[[models_computation/L495_truncated_spectral_ladder/evidence/verify/_index|verify/]]:
Verify leg for L495, preserved from the fresh-context adversarial verification
round: the full 44-rung grid re-derived on the verifier's own engine, preserved
-- Berkowitz characteristic polynomials, own Sturm isolation, primitivity at
every rung, strict envelope in two forms, strict rung monotonicity by interval
separation, the per-rung gap at all 12 shared flagship rungs by the exact
65th/7th-power comparison, and slope-1/2 m-independence. Exit 0 = zero
violations on the statement grid.

***

`main.py` verifies the full statement of
[[models_computation/L495_truncated_spectral_ladder/_index|L495]]:
quick mode runs flagship rungs {1..6} and spot rungs {2, 4} with
placement at E in {2, 4, 5, 6} (~0.15 s); full mode runs the
statement's complete ladders -- flagship rungs {1..10, 16, 20},
spot rungs {4, 8, 16, 20}, placement at E in {2, 4, 5, 6, 7, 8, 16}
(~31 s, Python 3.13). Exit 0 = green. Exact integer and Fraction
arithmetic only; deterministic; the claim-local linear-algebra and
Sturm helpers live in `util/`.
