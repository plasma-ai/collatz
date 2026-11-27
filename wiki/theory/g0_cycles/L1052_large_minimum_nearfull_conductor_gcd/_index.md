---
name: theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd
desc: "Primitive rational cycles can have large minima and an almost full conductor gcd."
tags: []
sources: []
id: L1052
statement: "There is a sequence of primitive positive rational 3x+1 periodic words with letters in {1,2,3}, K tending to infinity, Delta=2^A-3^K>0, and reduced denominator Q=Delta/gcd(Delta,rho)>1, such that A log(2)-K log(3) tends to zero, log(gcd(Delta,rho))/(A log(2)) and log(gcd(Delta,rho))/log(Delta) tend to one, the minimum odd orbit value divided by K tends to infinity, the ratio of maximum to minimum is less than 16, and every block quotient (x_i+1)/2^k_i eventually exceeds one. These words have gcd(A,K)>1. Thus those rational, size and spread restrictions do not imply a uniform logarithmic gcd bound with coefficient eta<1."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_proof|_proof]]: Argument and exact scope for L1052.

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/evidence/_index|evidence/]]: Exact executable author evidence for L1052.

***

This gives an exact obstruction to replacing full integrality by a
large minimum, bounded spread, positive block quotients, or a small
whole-word logarithmic margin. Its reduced denominator is always greater
than one, so it is not a counterexample to L526.

**Standing.** Author-recorded, tier 0. The construction and nonintegrality
proof are elementary. The near-critical sequence uses upper continued-fraction
convergents of the irrational number $\log_2 3$, without a frequency or
effectivity assertion.

**Domain fence.** Word primitivity does not imply coprimality of $A,K$.
Here $\gcd(A,K)>1$; a theorem restricted to coprime cells is not refuted.
An exception theorem could also retain this family explicitly. A spread
threshold smaller than 16 is not addressed.

Read [_proof.md](_proof.md) and run [the construction checks](evidence/_index.md).

## Roadmap

The counterfamily is complete at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] therefore keeps
full integer solutionhood, coprime-cell treatment, and noncoprime-cell
treatment as distinct obligations.
