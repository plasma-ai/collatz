---
name: theory/g0_cycles/L2521_fixed_correction_period_divisor
desc: >-
  L2521: A 941 shadow refutes confinement of two-state surplus to the fixed carry correction and second period.
tags: []
sources: []
id: L2521
statement: >-
  For every odd ell>=5 prime to three and every two distinct second
  marks in the (17,27) lane family with U=(0,0,1), let P be the
  all-one block polynomial, H_b the b_star block polynomial from
  L2519, and C=2P-H_b. Then gcd(D,C_2)/g divides ell*abs(C(3)C(-3)).
status: refuted
tier: 0
depends_on: [L2507, L2512, L2519]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2521_fixed_correction_period_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2521_fixed_correction_period_divisor/_refutation|_refutation]]: Full argument location and exact author scope for L2521.

***

The statement is false. At ell=1645 and marks (64,565), with
K=83895 and E=133245, the prime 941 divides both the denominator
and C_2 but neither g nor ell*C(3)*C(-3). Here
C(3)*C(-3)=46017121026699025 in absolute value, and
the actual full entry numerator is 416 modulo 941.

The full word and its legal least carry are replayed. A second compact
witness, ell=1547945 and marks (58344,843745), retains 941^2;
it is verified by the proved compact formulas rather than by
materializing its length-78945195 word. L2519 provides the same actual
carry in both cases, L2512 the residual factorization, and L2507 the
certificate definitions. Neither witness asserts C_2>=D.

The [refutation](_refutation.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] defines the tested certificate and its true divisor; [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]] supplies the residual formulas; [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]] certifies the actual carry of both witnesses.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated refutation. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
