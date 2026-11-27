---
name: theory/g0_cycles/unit_support/L7896_primitive_offset_support
desc: |
  Primitive denominator clearing misses the offset primes, but common scaling removes that support distinction and preserves normalized valuation deficits.
tags: []
sources: []
id: L7896
statement: |
  For any positive rational periodic word of the unit-3 affine map with
  positive integer exponents, all rotated states have the same reduced odd
  denominator d, coprime to 3. Multiplying by d gives ordinary odd states for
  the offset-d map, each coprime to d. Thus for d>1 the fixed seed d introduces
  primes absent from this primitive cleared source. This distinction is not
  invariant under common scaling: multiplying an ordinary source with positive odd offset c
  and its offset by rad(c) puts every prime of the new seed into the scaled source
  support, while preserving every normalized state n_i/c and valuation
  deficit v_p(n_i)-v_p(c). In particular at offset 594221 the ordinary source
  (821795,1529803,2591815,4184833), word (1,1,1,4), and its padded word
  (1,1,1,4,2) both normalize integrally, although the fixed seed has no new
  source prime and all normalized source states retain denominator 47.
  Consequently seed-prime containment alone does not distinguish ordinary
  unit sources from scaled nonunit-offset sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7896_primitive_offset_support

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7896_primitive_offset_support/_proof|_proof]]: Primitive denominator clearing misses the offset primes, but common scaling removes that support distinction and preserves normalized valuation deficits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.



**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
