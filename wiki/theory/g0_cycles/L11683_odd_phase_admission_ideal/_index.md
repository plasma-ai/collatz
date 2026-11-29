---
name: theory/g0_cycles/L11683_odd_phase_admission_ideal
desc: "Odd phase combinations are nonzero and have exact minimum unit-cleared size equal to the admission gcd."
tags: []
sources: []
id: L11683
statement: |
  Let w be a positive exponent word of length K and total A, D=2^A-3^K>0, C_i its rotated forcing numerators and g=gcd(D,C_0). For every integer coefficient vector of odd sum, N=sum_i c_i C_i is odd and nonzero; if D divides C_0, then D divides N and core6(N)>=D. Moreover the minimum of core6(N) over all such vectors is exactly g, where core6 removes all factors of 2 and 3 from the absolute value.
status: proved
tier: 0
lean: Collatz.L11683.claim
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L11683_odd_phase_admission_ideal

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11683_odd_phase_admission_ideal/_proof|_proof]]: Odd phase combinations are nonzero and have exact minimum unit-cleared size equal to the admission gcd.

***

**Statement.** Let w be a positive exponent word of length K and total A, D=2^A-3^K>0, C_i its rotated forcing numerators and g=gcd(D,C_0). For every integer coefficient vector of odd sum, N=sum_i c_i C_i is odd and nonzero; if D divides C_0, then D divides N and core6(N)>=D. Moreover the minimum of core6(N) over all such vectors is exactly g, where core6 removes all factors of 2 and 3 from the absolute value.

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L11683.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

The [proof](_proof.md) retains the full divisor and states where ordinary integrality enters.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/phase_certificates/evidence/_index|exact replay]] states its finite coverage and dependencies.

## Roadmap

The stated result has no remaining obligation at its author standing. The [[research/g0_cycles/nonaffine_words/phase_certificates/_index|whole-source sketch]] retains the open ordinary-source size and literal-descent requirements.
