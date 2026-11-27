---
name: theory/g0_cycles/L2561_fresh_determinant_prime_transfer
desc: "Target numerator cancellation allows ordinary transfer despite a fresh determinant prime."
tags: []
sources: []
id: L2561
statement: |
  For w=(1,3,2,1,1,2,5,1,1,4,7) and v=(1,1,1,1,1,5), the normalized
  3x+1 roots are 1/59 and 133/59. For every positive odd forcing b divisible
  by 59, both native 3x+b cycles are ordinary and their primitive periods
  are eleven and six. The target determinant is 295=5*59 while the source
  determinant 268258309 is not divisible by five. Thus divisibility of the
  radical of the target determinant by the source determinant is not necessary
  for fixed-word ordinary transfer as forcing varies. More generally, for
  fixed positive normalized words such transfer for every positive odd forcing
  holds exactly when the reduced target conductor divides the source conductor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:41:47Z
---

# theory/g0_cycles/L2561_fresh_determinant_prime_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2561_fresh_determinant_prime_transfer/_proof|_proof]]: Target numerator cancellation allows ordinary transfer despite a fresh determinant prime.

***

**Standing.** Author-recorded proof, tier 0, in [[theory/g0_cycles/L2561_fresh_determinant_prime_transfer/_proof|the complete scoped argument]]. No independent verification is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` for the exact witnesses and finite controls. Universal implications rest on the written proof.

## Roadmap

The stated claim is complete at author standing. The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement sketch]] still lacks a changed nontrivial ordinary target of lower original rank; this result does not supply it.
