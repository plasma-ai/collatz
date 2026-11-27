---
name: theory/g0_cycles/L2517_zero_block_multiplicity
desc: >-
  L2517: Concatenations of the zero blocks (3,1,1) and (2,1) have a complete minus-four multiplicity classification at every permitted root.
tags: []
sources: []
id: L2517
statement: >-
  Let e be a nonempty concatenation of blocks A=(3,1,1) and
  B=(2,1), of total length K, and let P_e(X)=sum_i 2^S_i X^(K-1-i).
  Then P_e(-4)=0. If a B occurs, numbering blocks from zero and
  writing j for the last B, the root is simple and
  v_2(P_e'(-4))=2K-j-4. If only A occurs, its multiplicity is
  exactly two. Every cut minimizing K*S_i-E*i lies at a block
  boundary, so the multiplicity classification also holds at every
  permitted minimum-discrepancy rotation.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2517_zero_block_multiplicity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2517_zero_block_multiplicity/_proof|_proof]]: Full argument location, exact scope and author standing for L2517.

***

The [proof](_proof.md) isolates the unique term of least two-adic
valuation in the differentiated concatenation identity. It covers
this exact block alphabet, with no inference about all primitive
source polynomials. A simple exact root alone does not exclude
finite-prime norm surplus.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
