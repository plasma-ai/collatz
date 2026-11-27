---
name: theory/g0_cycles/L1096_norm_divisibility_without_integrality
title: "Norm divisibility does not recover integer closure"
desc: "A positive coprime rational cycle whose word norm is divisible by the full conductor while the point is nonintegral."
tags: []
sources: []
id: L1096
statement: "For A=13, K=8 and odd positions q=(0,1,2,3,4,6,8,9), Delta=2^A-3^K=1631 and rho=7553, so the actual positive rational periodic point is 1079/233. If alpha^8=2 and xi=sum_i alpha^(13(7-i)+8q_i), the absolute field norm of xi with all factors two and three removed is 380023=7*233^2, divisible by Delta=7*233, although Delta does not divide rho."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Norm divisibility does not recover integer closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1096_norm_divisibility_without_integrality/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1096_norm_divisibility_without_integrality/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

For A=13, K=8 and odd positions q=(0,1,2,3,4,6,8,9), Delta=2^A-3^K=1631 and rho=7553, so the actual positive rational periodic point is 1079/233. If alpha^8=2 and xi=sum_i alpha^(13(7-i)+8q_i), the absolute field norm of xi with all factors two and three removed is 380023=7*233^2, divisible by Delta=7*233, although Delta does not divide rho.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

The necessary norm obstruction remains valid. Only its proposed converse is refuted; this is not an integer-cycle counterexample.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1096_norm_divisibility_without_integrality/evidence/main.py
```

The checker re-executes the witnesses checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.
