---
name: theory/g0_cycles/L1113_auxiliary_height_criterion
desc: "For a fixed unit-forced cyclic word, the optimal normalized nonzero auxiliary height tends to the reciprocal reduced denominator."
tags: []
sources: []
id: L1113
statement: |
  Let w be a binary word of length N>=1 and positive weight K,
  m>=3 an odd integer, f in {-1,1}, D=2^N-m^K, and rho_i the signed
  cyclic numerators for the shortcut map with odd branch (m*x+f)/2.
  Write x_i=rho_i/D=n_i/q in common lowest terms, q>0, and
  X=max_i abs(x_i). For M=2^h define mu_M to be the minimum of
  norm_1(c)*X/M over integer coefficient vectors c with M dividing
  c.rho and c.rho!=0. Then mu_M>=1/q and mu_M tends to 1/q as
  h tends to infinity. In particular a nonzero relation with
  norm_1(c)*X<M exists for some dyadic M if and only if q>1.
  Any such relation certifies nonintegrality of the cyclic word.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# theory/g0_cycles/L1113_auxiliary_height_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1113_auxiliary_height_criterion/_proof|_proof]]: For a fixed unit-forced cyclic word, the optimal normalized nonzero auxiliary height tends to the reciprocal reduced denominator.

[[theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/_index|evidence/]]: Checks all 106 retained finite coefficient certificates, symbolic coefficients on the seven-start (46,29) group, the Bezout construction, and six literal sign and multiplier controls.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
Lean warrant. The elementary proof is in [_proof.md](_proof.md).

**Conventions.** For a rotated word with odd positions \(p_j\), its
signed numerator is \(f\sum_jm^{K-1-j}2^{p_j}\). The common reduced
denominator is \(q=|D|/\gcd(|D|,|\rho_0|)\). The theorem includes
both signs of the rational orbit. The minimum only considers nonzero
signed dot products: exact homogeneous identities are excluded.

This theorem characterizes the unrestricted-modulus criterion for one
word. It does not construct a separator uniformly at the fixed transfer
modulus \(2^{N+J}\), nor establish that a hypothetical positive integer
3x+1 word has \(q>1\).

## Evidence

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/main.py
```

The retained asset `evidence/assets/auxiliary_separators.json` contains
one exact vector for each of the 7 necklaces at (8,5) and 99 at (13,8).
They were found by integer lattice reduction; the checker uses sparse
numerator sums and complete necklace generation, with no lattice package.
It also reconstructs the symbolic seven-start coefficients, the large-modulus
Bezout construction and six literal control orbits. See
[[research/g0_cycles/phase_sensitive_cycle_counting/auxiliary_relations|the
signed construction and its exact zero-return failure]]. Runtime is seconds.

## Roadmap

The stated limit and equivalence are proved at author standing.
[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|L1118
gives an explicit fixed-modulus construction and qualified completeness
on the nontrivial positive 3x+1 cells]]. Deriving strictness there
without assuming nonintegrality remains open. Neither completeness
criterion supplies that missing premise by itself.
