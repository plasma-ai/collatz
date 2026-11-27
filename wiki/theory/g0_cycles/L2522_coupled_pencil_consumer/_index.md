---
name: theory/g0_cycles/L2522_coupled_pencil_consumer
desc: >-
  L2522: Resultant coefficient contents retain the full source divisor and impose a common residue root on all actual observations.
tags: []
sources: []
id: L2522
statement: >-
  Let K>=2, D=2^E-3^K>0 and let nonzero integral f>=0 be a forcing
  for the balanced closure matrix of L2494. Put h_0=sigma(f),
  h_(j+1)=sigma(2h_j), P_a=sum_i a_i*2^ceil(Ei/K)*X^(K-1-i),
  F_+=X^(K+1)-3*2^E and g=gcd(D,P_f(3)). For r>=1 let Pcal_r
  be the core, removing only two and three, of the integer coefficient
  content of Res_X(F_+,P_h0+sum_(j=1)^(r-1) T_j*P_hj).
  Then Pcal_r is positive, g divides Pcal_r, and Pcal_(r+1)
  divides Pcal_r. For each prime p not dividing six, p divides
  Pcal_r exactly when F_+ and all P_hj, j<r, have a common root
  over the algebraic closure of F_p. Hence gcd(C_2,Pcal_r) is a
  positive full-g divisor of C_2.
status: proved
tier: 0
depends_on: [L2494, L2507]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2522_coupled_pencil_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2522_coupled_pencil_consumer/_proof|_proof]]: Full argument location and exact author scope for L2522.

***

The parameters T_j are independent indeterminates. Content means
coefficient gcd, not the gcd of values at integer parameters.
The proof uses the common monic factor X-3 modulo the full g and
the product formula for a resultant over an algebraic closure.
The latter proves a prime-support criterion; the full-g retention
is a separate argument over Z/gZ, with no squarefree reduction.

L2494 supplies integral actual odometers. L2507 supplies positivity
of the upper anchor and defines C_2. The consumer alone supplies no
strictness estimate.

The [proof](_proof.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] supplies the integral actual odometers; [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] gives the nonzero upper anchor and C_2.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated result. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
