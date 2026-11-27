---
name: theory/g0_cycles/L11656_unbounded_resonant_lag_failure
desc: "Native cycles with unbounded normalized minimum reject every eligible two-level lag."
tags: []
sources: []
id: L11656
statement: |
  For every odd h>=3 and B congruent to 3h modulo 4 with E=B-h+1>1 and D=2^(5B+4)-3^(5h)>0, let w=(1^(h-1),E)^4(1^(h-1),E+4). Its native positive odd integer cycle has original period 5h, cancels the entire source 5-part, and rejects every eligible L11649 lag interpolation: the only eligible lags are h,2h,3h,4h and every target phase has reduced denominator 5. Normalized source minima min(X)/d are unbounded within this family.
status: proved
tier: 0
depends_on: [L11649, L11654]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# theory/g0_cycles/L11656_unbounded_resonant_lag_failure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_proof|_proof]]: Exact argument and scope of L11656.

***

**Statement.** For every odd h>=3 and B congruent to 3h modulo 4 with E=B-h+1>1 and D=2^(5B+4)-3^(5h)>0, let w=(1^(h-1),E)^4(1^(h-1),E+4). Its native positive odd integer cycle has original period 5h, cancels the entire source 5-part, and rejects every eligible L11649 lag interpolation: the only eligible lags are h,2h,3h,4h and every target phase has reduced denominator 5. Normalized source minima min(X)/d are unbounded within this family.

**Standing.** Author-recorded proof, tier 0. The
[[theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_proof|exact argument]] retains its hypotheses. No independent
verification or Lean warrant is claimed.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]] states which exact inputs are replayed and which
claims have general written arguments.

The proof uses the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag rule]] and the [[theory/g0_cycles/L11654_prime_power_lag_admission/_index|exact prime-power criterion]].

The proof uses the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag rule]] and the [[theory/g0_cycles/L11654_prime_power_lag_admission/_index|exact prime-power criterion]].

## Roadmap

The [[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]] keeps ordinary admission, target
selection, closure, nontriviality and the original primitive rank separate.
This statement supplies no uniform ordinary source coverage.
