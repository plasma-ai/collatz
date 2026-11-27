---
name: theory/g0_cycles/L11685_small_odd_weight_phase_supplier
desc: "Even floor-qualified primitive no-half words need not have a strict odd trinomial with coefficient magnitudes one or two."
tags: []
sources: []
id: L11685
statement: |
  For every primitive binary exponent word w of length K and total A with K>=1636, gcd(K,A)=1, log2(3)<A/K<2, and native normalized minimum min_i X_i/d>=330750, there exist three phase indices, permitting repetitions, and coefficients in {-2,-1,1,2} of odd sum such that core6(c_1 X_i+c_2 X_j+c_3 X_k)<d, where C_i are the rotated forcing numerators, D=2^A-3^K, g=gcd(D,C_0), d=D/g and X_i=C_i/g.
status: refuted
tier: 0
depends_on: [L11683]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# theory/g0_cycles/L11685_small_odd_weight_phase_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11685_small_odd_weight_phase_supplier/_refutation|_refutation]]: Even floor-qualified primitive no-half words need not have a strict odd trinomial with coefficient magnitudes one or two.

***

**Statement.** For every primitive binary exponent word w of length K and total A with K>=1636, gcd(K,A)=1, log2(3)<A/K<2, and native normalized minimum min_i X_i/d>=330750, there exist three phase indices, permitting repetitions, and coefficients in {-2,-1,1,2} of odd sum such that core6(c_1 X_i+c_2 X_j+c_3 X_k)<d, where C_i are the rotated forcing numerators, D=2^A-3^K, g=gcd(D,C_0), d=D/g and X_i=C_i/g.

**Standing.** Author-recorded refutation, tier 0. No independent review or Lean warrant is claimed.

The [refutation](_refutation.md) retains the full divisor and states where ordinary integrality enters.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|exact replay]] states its finite coverage and dependencies.

## Roadmap

The stated refutation has no remaining obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] retains the open ordinary-source size and literal-descent requirements.

**Dependency roles.** [[theory/g0_cycles/L11683_odd_phase_admission_ideal/_index|L11683 supplies the full-divisor odd-combination consumer]].
