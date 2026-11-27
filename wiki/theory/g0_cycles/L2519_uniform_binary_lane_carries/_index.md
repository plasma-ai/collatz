---
name: theory/g0_cycles/L2519_uniform_binary_lane_carries
desc: >-
  L2519: Exact first and second least carries on coprime binary lanes of the (17,27) base.
tags: []
sources: []
id: L2519
statement: >-
  Let epsilon_i=ceil(27(i+1)/17)-ceil(27i/17), repeated over pq
  blocks, where p,q>=2 are coprime. Let U,V be nonzero binary words
  of periods p,q. Put f_(17j+1)=1+U_j, f_(17j+15)=1+V_j and f=1
  elsewhere, with cyclic indices. Set h_0=f and h_(r+1)=sigma(2h_r)
  for the balanced closure matrix. The least odometer of 2f is the
  17-periodic u_star displayed below, and h_1=b_star+2U_j*delta_1+
  2V_j*delta_15 on block j. The least odometer for 2h_1 has boundary
  u_(17j)=298+V_(j-1), and h_2=b_2+U_j*d+V_j*delta_16+
  3V_(j-1)*delta_0, with the displayed fixed vectors. No mark-gap
  or background-reset hypothesis is required. The literal source
  associated to f has every value greater than 54.
status: proved
tier: 0
depends_on: [L2494, L2512, L2518]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2519_uniform_binary_lane_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2519_uniform_binary_lane_carries/_proof|_proof]]: Full argument location and exact author scope for L2519.

***

The fixed vectors, with phases numbered zero through sixteen, are

```text
u_star=(161,121,91,137,103,155,116,87,131,98,148,111,83,125,94,142,107),
b_star=(1,1,1,1,1,3,2,1,3,0,2,3,1,1,0,0,1),
b_2=(0,2,0,1,0,0,0,1,1,1,3,2,1,2,1,3,0),
d=(0,0,1,-1,1,3,0,0,0,0,0,0,0,0,0,0,0).
```

Literal labels are e_i=epsilon_i+log2(f_(i+1))-log2(f_i).
L2512 gives this closed positive unit source and primitivity when
the two binary words have full periods. L2494 supplies stabilization;
L2518 identifies its least nonnegative closed carry. Monotone
promotion through the same cyclic marks proves leastness of both
displayed candidates.

The [proof](_proof.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] supplies legal stabilization; [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]] supplies the literal lane source and normalization; [[theory/g0_cycles/L2518_persistent_literal_carries/_index|L2518]] identifies its least nonnegative closed carry.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated result. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
