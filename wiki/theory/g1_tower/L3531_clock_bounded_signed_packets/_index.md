---
name: theory/g1_tower/L3531_clock_bounded_signed_packets
desc: "Fixed-width finiteness for nondegenerate signed packets with bounded exponent clocks; cancellation examples and the unresolved H1 supplier."
tags: []
sources:
  - library/evertse_1984_sums_of_s_units
id: L3531
statement: |
  Fix a positive odd integer M, an integer r>=1, and kappa>0, lambda>1.
  There are finitely many signed integer packets with 1<=n<=r coordinates
  x_0=b*M*2^u_0*3^a and x_i=c_i*2^u_i*3^v_i (1<=i<n), where b,c_i
  are nonzero and prime to 6, all exponents are nonnegative integers,
  0<=u_i<=K, 0<=v_i<=a, min_i u_i=0, v2(sum_i x_i)=K>=1, every
  nonempty subsum is nonzero, and
  K-lambda*log2(|b| product_i |c_i|)-kappa*a>1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:44:38Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3531_clock_bounded_signed_packets

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3531_clock_bounded_signed_packets/_proof|_proof]]: Fixed-dimensional finiteness, signed affine packet transport, and finite cancellation families with their limitations.

[[theory/g1_tower/L3531_clock_bounded_signed_packets/evidence/_index|evidence/]]: Exact finite checks of signed packet clocks, coefficients, cancellation, and cyclic zero subsums.

***

Fix a positive odd integer M, an integer r>=1, and parameters kappa>0 and
lambda>1. A packet has at most r nonzero integral coordinates

```
x_0=b*M*2^u_0*3^a,
x_i=c_i*2^u_i*3^v_i       (1<=i<n<=r).
```

The signed coefficients b,c_i are prime to 6. Put P=|b| product_i |c_i|.
Require 0<=u_i<=K, 0<=v_i<=a, min_i u_i=0, exact valuation
v2(sum_i x_i)=K>=1, and no nonempty zero subsum. The original bank
coordinate remains explicitly identified. Then only finitely many such
packets satisfy

```
K-lambda*log2(P)-kappa*a>1.
```

This is fixed-width finiteness. It supplies neither an effective cutoff
nor a bound uniform in r. The
[[theory/g1_tower/L3531_clock_bounded_signed_packets/_proof|proof]] applies
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's published
Theorem 2]] with its coefficient factors and maximum height retained.

The proof also gives exact signed cancellation constructions on finite
integer reset families. The
[[theory/g1_tower/L3531_clock_bounded_signed_packets/evidence/_index|executable evidence]] checks
those constructions and zero subsums on cyclic controls. They repair
particular scalar loss examples, not
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The remaining
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|transport
supplier]] must obtain cofinal strong packets at one original integer
with fixed width, or prove a suitable growing-width arithmetic bound.

## Roadmap

The stated fixed-width packet finiteness and finite cancellation constructions are closed at author standing (tier 0, consuming Evertse 1984 Theorem 2; no independent review or Lean formalization). Supplying cofinal fixed-width strong packets at one original integer (or a growing-width bound) in [[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|the resonance-transport sketch]] remains open.
