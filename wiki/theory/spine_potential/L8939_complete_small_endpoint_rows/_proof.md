---
name: theory/spine_potential/L8939_complete_small_endpoint_rows/_proof
desc: "Proof of L8939: Exact complete rows through endpoint 40, with an analytic infinite-source remainder."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# theory/spine_potential/L8939_complete_small_endpoint_rows/_proof

***

Use [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933's actual renewal transfer]].
For any actual path m to y, positive affine carry gives
lambda_t(m)^s<=(y/m)^s. As alpha+s=3/2,

```text
sum_(m>M:R^N(m)=y) v(m)L_N(m)
 <= y^s sum_(m>M) a(m)m^(-3/2).                         (1)
```

The divisor identity proves
A(M)=M+sum_(j>=1)2^(j-1)floor((M+1)/3^j)<=2M+1.
Extend A to real arguments as its counting function. Partial summation,
with the negative lower boundary retained, yields

```text
sum_(m>M)a(m)m^(-3/2)
 = -A(M)M^(-3/2)+(3/2)integral_M^infinity A(x)x^(-5/2)dx
 <= [6M+1-A(M)]/M^(3/2).                               (2)
```

The upper boundary vanishes. Equations (1)--(2) establish the arbitrary
N tail statement, with no stopping assumption.

For N=16 choose M=9,000,000=3000^2. The exact values are

```text
A(M)=17,956,156,
[6M+1-A(M)]/M^(3/2)=2,402,923/1,800,000,000.             (3)
```

The retained entry point enumerates every source 3<=m<=M. It follows
sixteen actual renewals, retaining the odd count o and ordinary time t.
For each endpoint 3<=y<=40 the source contributes the fourth root of

```text
(3^o/2^t) 2^(4v_3(m+1)-4v_3(y+1)) [(y+1)/(m+1)]^5.    (4)
```

Every fourth root is rounded upward on denominator 2^48 by integer
square roots and an exact fourth-power comparison. The sum of these
rational upper bounds is increased by (3) times an upward enclosure of
[y(y+1)^5/a(y)^4]^(1/4), the factor dividing the tail by v(y).
All 38 resulting rational numbers are strictly below 1/2. The largest,
at y=40, is exactly

```text
15417258070782743199173 / 42221246506598400000000 < 1/2.
```

The finite-source upper numerator there is 4742023584113 on denominator
2^48, from 70,899 sources. At y=13, 1,854 sources give a complete bound
less than 0.068673. Endpoint 20 has no R-preimage by the size gap, so
its actual row is zero, even though the generic tail estimate is positive.

The acceleration is exact: T^8(256q+r)=3^o_8(r)q+T^8(r).
All fixed-width multiplications and additions are checked for overflow
before evaluation. Floating exponents merely initialize bit lengths;
integer power-of-two comparisons correct them. These operations are
also compared to arbitrary-precision renewal arithmetic on 1,157
prescribed sources. Deleting a source once it enters {1,2} computes D
exactly, since that core cannot return to an exterior endpoint. It does
not delete the core tail from the conditional consumer.

This proof requires the retained exact enumeration, not cached success
output. It proves finitely many endpoints with their entire source sums;
it does not extrapolate to y>40. The
[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|exterior comparison fails at a larger endpoint]],
without changing the finite-endpoint statement proved here.
