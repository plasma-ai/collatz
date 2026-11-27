---
name: theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss
title: "Noncoprime grouped coordinates lose integrality"
desc: "Positive integral grouped coordinates in the degree-K field can conceal a nonintegral rational cycle when gcd(A,K)>1."
tags: []
sources: []
id: L1097
statement: "For A=10, K=6, q=(0,1,2,3,4,5), Delta=295 and the actual positive rational periodic point is 133/59. With alpha^6=2, beta=alpha^10-3, e_i=10(5-i)+6q_i, xi=sum_i alpha^e_i and eta=sum_i y_i alpha^e_i, one has xi=beta eta and eta has power-basis coefficients (1568,0,1216,0,992,0). Thus eta is an integral nonnegative-coordinate element although the orbit is nonintegral."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Noncoprime grouped coordinates lose integrality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

For A=10, K=6, q=(0,1,2,3,4,5), Delta=295 and the actual positive rational periodic point is 133/59. With alpha^6=2, beta=alpha^10-3, e_i=10(5-i)+6q_i, xi=sum_i alpha^e_i and eta=sum_i y_i alpha^e_i, one has xi=beta eta and eta has power-basis coefficients (1568,0,1216,0,992,0). Thus eta is an integral nonnegative-coordinate element although the orbit is nonintegral.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

This defeats recovery from the grouped field coordinates. It does not refute an all-cell construction retaining all K distinct odd positions.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/evidence/main.py
```

The checker re-executes the witnesses checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.
