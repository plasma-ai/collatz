---
name: theory/g0_cycles/L1050_small_block_divisor_certificate
desc: "Positive integer cycles have no nontrivial one-block or two-block word."
tags: []
sources: []
id: L1050
statement: "Let w be an odd-step exponent word for 3x+1, decomposed cyclically into m blocks (1^(k_i-1), l_i+1), with k_i,l_i positive integers. Put K=sum k_i, A=sum(k_i+l_i), rho=sum_{j=0}^{K-1} 3^(K-1-j) 2^(sum_{i<j} e_i), and Delta=2^A-3^K. If m is 1 or 2, Delta>0 and Delta divides rho, then all blocks are (k_i,l_i)=(1,1), and rho/Delta=1. The proof imports L328's published-source-qualified effective irrationality measure and uses exact finite checks after proving K<100 for m=1 and K<320 for m=2."
status: proved
tier: 0
depends_on: ["L328"]
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1050_small_block_divisor_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1050_small_block_divisor_certificate/_proof|_proof]]: Argument and exact scope for L1050.

[[theory/g0_cycles/L1050_small_block_divisor_certificate/evidence/_index|evidence/]]: Exact executable author evidence for L1050.

***

This is a reconstruction of the established exclusion of nontrivial
one- and two-block cycles, using divisor size and a small exact remainder.
It does not bound the number of blocks of a general cycle.

**Standing.** Author-recorded, tier 0. The finite reduction consumes [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]];
its published transcendence input is imported, not proved here. No
unrefereed Simons--de Weger revision is a premise. The two-block equations
agree with [[../library/simons_2005_no_two_cycles/_index|Simons's published two-cycle analysis]].

**Integrality and controls.** The positive integer block quotients supply
the exponential upper bounds. Rational positivity alone does not. The
3x−1 controls through 5 and 17 and the negative 3x+1 controls have negative
Delta; the 5x+1 controls through 13 and 17 have a different multiplier.
All are replayed by the evidence entry point.

Read [_proof.md](_proof.md) and run [the evidence](evidence/_index.md).

## Roadmap

The stated small-block result is closed at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] records
the missing uniform-in-block-count step; this result supplies its first test.
