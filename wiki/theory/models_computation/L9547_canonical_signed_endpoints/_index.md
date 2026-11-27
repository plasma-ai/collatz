---
name: theory/models_computation/L9547_canonical_signed_endpoints
desc: "Signed reflection identifies the actual endpoint of a nonzero canonical parity cylinder with its least residue modulo the odd multiplier power."
tags: []
sources: []
id: L9547
statement: |
  For odd a>=3, c in {-1,1}, n>=1 and an integer 0<x<2^n,
  let k be the odd-step count of the first n iterates of the shortcut map
  T_a^c. Then T_a^c^n(x)+T_a^(-c)^n(2^n-x)=a^k, so
  0<T_a^c^n(x)<a^k. If 2^n y=a^k x+C is its exact affine
  identity, y is the least nonnegative residue of C*2^(-n) modulo a^k.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9547_canonical_signed_endpoints

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9547_canonical_signed_endpoints/_proof|_proof]]: Signed reflection identifies the actual endpoint of a nonzero canonical parity cylinder with its least residue modulo the odd multiplier power.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9547_canonical_signed_endpoints/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The endpoint identity is complete at author standing. The
[[research/record_depth_duality/escaping_images/residue_fast|residue FAST sketch]]
requires an additional uniform lower bound on the original source of
distinct canonical paths. This identity alone supplies no such floor.
