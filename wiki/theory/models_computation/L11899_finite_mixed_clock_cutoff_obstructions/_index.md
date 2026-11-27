---
name: theory/models_computation/L11899_finite_mixed_clock_cutoff_obstructions
desc: "Explicit clock words exceed the unit-prefactor completion cutoff and retain same-source derivative charges."
tags: []
sources: []
id: L11899
statement: |
  For the exact period inputs clock_periods.json held with primitive_quotients/evidence, the one-clock word with ell1009,b5,m1014 has no nonzero nonnegative integer kernel vector, and every complete integer family for its m-by-2m difference-Hankel kernel has height greater than(512/81)^m. The two-clock inputs(ell,b,c,m)=(1009,116,120,1245) and(2003,160,164,2327) have no nonzero kernel polynomial A+(x-1)B with A,B coefficientwise nonnegative, deg A<2m, deg B<2m-1, and their complete families also exceed(512/81)^m. A height-one kernel polynomial P=(x-1)S_ell S_b in the first case, or P=(x-1)^2 S_ell S_b S_c in the other cases, has positive entrance at every positive integer binary9/8 realization and forces B_(m,2m)<1. These are finite all-scale/unit-prefactor obstructions only; no eventual arbitrary-prefactor or actual-eternal-source conclusion follows.
status: proved
tier: 0
depends_on: [L11897]
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11899_finite_mixed_clock_cutoff_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11899_finite_mixed_clock_cutoff_obstructions/_proof|_proof]]: Explicit clock words exceed the unit-prefactor completion cutoff and retain same-source derivative charges.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

For the exact period inputs clock_periods.json held with primitive_quotients/evidence, the one-clock word with ell1009,b5,m1014 has no nonzero nonnegative integer kernel vector, and every complete integer family for its m-by-2m difference-Hankel kernel has height greater than(512/81)^m. The two-clock inputs(ell,b,c,m)=(1009,116,120,1245) and(2003,160,164,2327) have no nonzero kernel polynomial A+(x-1)B with A,B coefficientwise nonnegative, deg A<2m, deg B<2m-1, and their complete families also exceed(512/81)^m. A height-one kernel polynomial P=(x-1)S_ell S_b in the first case, or P=(x-1)^2 S_ell S_b S_c in the other cases, has positive entrance at every positive integer binary9/8 realization and forces B_(m,2m)<1. These are finite all-scale/unit-prefactor obstructions only; no eventual arbitrary-prefactor or actual-eternal-source conclusion follows.

The argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|The research owner states the full conditional consumer, scope limits and unresolved source-price supplier]].

**Dependency roles.** [[theory/models_computation/L11897_boundary_clock_primitive_quotient/_index|L11897 supplies the primitive coordinate and integer-basis construction]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py
```

The evidence index states the exact finite coverage; it does not prove the open universal supplier.

## Roadmap

The stated result is complete at author standing. The universal source-qualified supplier and the separate arbitrary-endpoint DEPTH and matching FAST inputs remain open.
