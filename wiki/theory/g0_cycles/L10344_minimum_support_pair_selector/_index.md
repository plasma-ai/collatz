---
name: theory/g0_cycles/L10344_minimum_support_pair_selector
desc: A positive unit rational cycle refutes choosing a subunit pair only among rotations with minimum prefix disagreement.
tags: []
sources: []
id: L10344
statement: For every primitive positive exponent word with D=2^E-3^K>0, rational unit-cycle vertices x_i=N_i/D>1, and minimum prefix disagreement mu=3, there is a pair attaining mu for which core_6(N_i-N_j)<D. Here core_6 removes all powers of two and three from a nonzero integer, and prefix disagreements use the P_i(l) convention of L10341.
status: refuted
tier: 0
depends_on: []
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T22:37:41Z
---

# theory/g0_cycles/L10344_minimum_support_pair_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10344_minimum_support_pair_selector/_refutation|_refutation]]: A positive unit rational cycle refutes choosing a subunit pair only among rotations with minimum prefix disagreement.

***

**Standing.** Refuted at author tier 0 by the exact counterexample in [_refutation](_refutation.md).

The failure blocks selecting a pair solely by minimum prefix disagreement. [[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|Allowing every pair within the same mu<=3 domain]] is a different, still-open proposal.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|shared exact evidence]] checks all seven minimum-support pairs and the longer-pair repair.

## Roadmap

The stated selector is false. The unrestricted pair choice within the restricted word class remains open.
