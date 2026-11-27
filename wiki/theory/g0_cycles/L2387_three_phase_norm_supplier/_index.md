---
name: theory/g0_cycles/L2387_three_phase_norm_supplier
desc: "Three unweighted distinct phases do not uniformly supply a strict norm certificate."
tags: []
sources: []
id: L2387
statement: |
  For every primitive positive rational 3x+1 cycle of coprime totals not
  both even, with minimum at least 3 and at least three quadratic half
  phases, some three distinct half phases with coefficients in {-1,1}
  have a nonzero sum Gamma satisfying J_6(N(Gamma))<1, where
  J_6(t)=|t|*2^(-v_2(t))*3^(-v_3(t)) for nonzero rational t.
status: refuted
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2387_three_phase_norm_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2387_three_phase_norm_supplier/_refutation|_refutation]]: Three unweighted distinct phases do not uniformly supply a strict norm certificate. Argument and exact scope.

***

The counterexample is the word (1,1,1,1,4), of totals (5,8) and denominator
13. An integer offset repairs this particular failure. Arbitrary offsets
still face [[theory/g0_cycles/L2382_offset_norm_detection/_index|L2382's nonintegrality-detection limitation]].

**Dependency role.** [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 defines the A-clock coordinates used in the counterexample]].

**Standing.** Author-recorded refutation, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_refutation.md](_refutation.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
