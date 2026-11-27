---
name: theory/g0_cycles/L10333_single_record_criterion
desc: "A best upper logarithmic gap forces exactly one homogeneous record for every exponent word with those counts."
tags: []
sources: []
id: L10333
statement: |
  Let K>=1, E>=K, alpha=log_2(3), and delta=E-alpha*K>0.
  Suppose delta<=ceil(alpha*j)-alpha*j for every integer 1<=j<K.
  Then every positive exponent word e_0,...,e_(K-1) with sum E
  has exactly one homogeneous record: a rotation for which every
  proper prefix gain 3^j/2^(e_r+...+e_(r+j-1)) exceeds rho=3^K/2^E.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10333_single_record_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10333_single_record_criterion/_proof|_proof]]: A best upper logarithmic gap forces exactly one homogeneous record for every exponent word with those counts.

***

**Standing.** Author-recorded proof, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10333_single_record_criterion/_proof|The argument]] gives the full scope and proof.

The criterion depends only on $K,E$, not on an offset or
ordinary integer occupancy. It applies to $(K,E)=(17,27)$ and explains
the single records of both retained offset-five 17-cycles. It refutes
using near balance alone to force two records, while leaving any
unit-specific multiplicity assertion open.

## Roadmap

A multiple-record argument needs an additional ordinary-unit theorem
excluding these count cells or their possible integer cycles. The
criterion supplies no such exclusion.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
