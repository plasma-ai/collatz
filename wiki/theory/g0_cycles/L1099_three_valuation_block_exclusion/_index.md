---
name: theory/g0_cycles/L1099_three_valuation_block_exclusion
title: "Exclusion of the valuation family 3^p 1^q 2^r"
desc: "A restricted cycle exclusion using integer block growth, the qualified published Rhin bound, and a complete exact finite remainder."
tags: []
sources: []
id: "L1099"
statement: "For every p,q,r>=1, the shortcut 3x+1 map has no positive integer periodic point whose cyclic odd-to-odd valuation word is a rotation of 3^p 1^q 2^r. Exponents here mean repetition of valuation letters; the odd count is K=p+q+r and the odd/even block count is m=p+r."
status: "proved"
tier: 0
depends_on: ["L1100"]
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Exclusion of the valuation family 3^p 1^q 2^r

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1099_three_valuation_block_exclusion/_proof|_proof]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1099_three_valuation_block_exclusion/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

For every p,q,r>=1, the shortcut 3x+1 map has no positive integer periodic point whose cyclic odd-to-odd valuation word is a rotation of 3^p 1^q 2^r. Exponents here mean repetition of valuation letters; the odd count is K=p+q+r and the odd/even block count is m=p+r.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_proof.md](_proof.md).

This excludes three constant-valuation blocks of the stated values. It is not m=3, a level-arc bound, or an arbitrary-word descent.

The proof uses [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, p. 160, display (7)]],
`|A ln 2-K ln 3|>=A^(-13.3)` for A>=K,A>=2. Its recorded source status
is **claims checked; proof not verified**. The external source proof and computation
are not reverified here; the conclusion inherits that qualification.

**Dependency roles.** [[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|L1100 supplies the constant-block residual identity]] used to retain the unit-pivot converse.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1099_three_valuation_block_exclusion/evidence/main.py
```

The entry point re-executes the three_block checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated claim has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.
