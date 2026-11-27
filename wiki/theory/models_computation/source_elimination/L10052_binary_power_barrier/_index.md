---
name: theory/models_computation/source_elimination/L10052_binary_power_barrier
desc: A binary-language constant floor excludes all formal power matches; equal-clock numerical matches require at least A+1 source even steps.
tags: []
sources: []
id: L10052
statement: "For every finite prefix w of 1111{1101110,1110110}^omega, the formal value T_w(-10) is below -1, whereas T_v(-1)>=-1 for every finite binary word v. Hence no such source word and power-endpoint donor word can have identical affine constant terms, at any pair of clocks or any exponent offset. More quantitatively, at synchronized zero-defect states the integral carry satisfies c>7. If A>=4, m=A+d>=1, and native trajectories from 3^A-10 and 3^m-1 meet after the same t endpoint steps while the source word is such a prefix, then its even count H satisfies H>=A+1. The numerical lower bound is not asserted at unequal endpoint clocks."
status: proved
tier: 0
depends_on: [L10050]
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10052_binary_power_barrier

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10052_binary_power_barrier/_proof|_proof]]: Constant-floor separation, an all-offset numerical even-cost bound, and its exact clock limitation.

***

The [proof](_proof.md) is an all-word, all-offset argument, with an
explicit positive counterexample to extending the numerical inequality
to unequal clocks. Standing is author-recorded.

**Dependency role.**
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050 supplies the affine word bound and the exact distinction between formal identities and numerical roots]].

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part power`.
Finite algebraic root tests supplement the written universal inequalities.
They are not an exclusion of all numerical power meetings or all integer
survivors of the language.

## Roadmap

The stated obstruction is closed at author scope. Its scope leaves
changed donor constants below -1 and independent-clock numerical witnesses
available to the [[research/models_computation/native_quotient/_index|supplier construction]].
