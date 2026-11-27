---
name: theory/g0_cycles/L2515_fixed_lane_residual_bound
desc: >-
  L2515: The fixed infinite shadow family has a strict single-root cofactor bound and bounded true residual content.
tags: []
sources: []
id: L2515
statement: >-
  In the fixed-base family of L2513 with n=17,m=27,p=7,q=3*5^t,
  t>=1, i=1,j=15, U marked only at six and V marked at zero and
  the constructed odd position ell, write P_f=HR and D=H(3)S as
  in L2512. Then 0<abs(R(-3))<565*S/1000 and
  gcd(S,R(3)) divides 1015513. In particular gcd(S,R(-3))<S.
  These bounds concern the specified fixed base and single-mark U;
  they assert no upper bound for the full common resultant divisor.
status: proved
tier: 0
depends_on: [L2512, L2513]
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2515_fixed_lane_residual_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2515_fixed_lane_residual_bound/_proof|_proof]]: Full argument location, exact scope and author standing for L2515.

***

The [proof](_proof.md) uses the exact alternating two-mark polynomial
and the coprimality of B^ell+A^ell with B^q-A^q for odd q.
Its size comparison is an exact rational inequality.

Dependency roles: [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]]
supplies the cofactor expression; the fixed family in
[[theory/g0_cycles/L2513_unbounded_denominator_shadows/_index|L2513]]
supplies the opposite-parity marks and absence of true five-content.
Other residue roots remain outside the estimate.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
