---
name: theory/g2_divergence/L4757_finite_exact_power_cover/_proof
title: Proof and executable cover of the finite power interval
desc: An exact scaled isometry partitions every admissible parameter into a group exit or a singleton with a checked ordinary future.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Proof and executable cover of the finite power interval

***

The finite computation is an essential part of
[[theory/g2_divergence/L4757_finite_exact_power_cover/_index|L4757]].
Its entry point is
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/_index|the full phase-filter evidence]].
It reconstructs every cylinder and every terminal singleton without
reading stored success output. This page gives the mathematical invariant
and records the resulting finite counts.

If a=1 modulo ten, then Z_a is odd. The remaining integral parameters
are a=10j+6, with 0<=j<=10^19-1, and

```text
Z(j)=(C B^j-7)/22, C=7*3^20, B=3^30.
```

For distinct nonnegative integers j,j', lifting the exponent yields

```text
v_2(Z(j)-Z(j'))=2+v_2(j-j').                    (1)
```

Modulo sixteen, the four parameter classes j=0,1,2,3 modulo four
give Z=8,4,0,12 respectively. Thus exactly the class j=2 modulo
four is outside D, and the admissible population is 3*10^19/4.

For a departure word w of total time T, the affine identity gives
the congruence

```text
3^O_w Z(j)+E_w=0 modulo 2^T.                   (2)
```

It specifies the literal departure depths, not merely integrality of
an unrelated endpoint: each prescribed block has an odd multiplier
and the preceding precision is a prefix of (2). By (1), the parameters
fulfilling (2) form either no class or one class modulo
2^max(T-2,0). Starting from all j, extend by both possible depths
and test every lift of this class. The children are disjoint because
distinct departure words prescribe different parity cylinders. A class
that cannot extend has exited, and all its parameters have a known
future no longer than the tracked prefix. The exiting block is excluded
by the explicit replay convention.

Once parameter precision reaches 64 bits, a class contains at most one
j in the interval. Replaying that single fixed parameter, with increasing
modular precision, either finds its exit or reports unresolved. No
unresolved leaf is accepted. Non-singleton prefixes have time at most
69. The two small parameters whose threshold 4a could be reached before
that stopping precision are replayed separately. Thus the finite tree,
the singleton checks and those small-parameter checks exhaust the interval.

The complete census is

| Quantity | Value |
| --- | ---: |
| Admissible parameters | 7,500,000,000,000,000,000 |
| Group exits | 7,499,999,999,999,828,857 |
| Singleton leaves | 171,143 |
| Greatest group-exit future time | 62 |
| Greatest cylinder precision | 69 |
| Greatest singleton future time | 88 |
| Unresolved leaves or failures of fut(Z_a)<4a | 0 |

The maximum occurs at a=83595597297259039846. Its accepted word is
32222322232322333333222222. Independently substituting the same
original exponent 3a+2 into every affine cut verifies all departure
depths, terminal depth two and the subsequent depth-four exit.

The general parameter-bit tree and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/finite_cover|boundary arithmetic cover]]
agree on these conclusions. Their node counts differ by one initial node;
this has no effect on the partition. A small complete comparison also
replays the first 1,000 parameters as full ordinary integers.

No infinite-parameter conclusion follows from tree termination on this
finite interval. In particular, (1) permits a chosen finite cylinder at
a changing parameter and does not bound an infinite fixed-parameter future.
