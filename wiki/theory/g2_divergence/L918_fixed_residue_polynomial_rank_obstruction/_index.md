---
name: theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction
desc: |
  Positive guarded 110 blocks expand while returning to a fixed binary
  residue, excluding every finite lexicographic natural-valued rank
  whose coordinates are fixed-residue polynomials in the value.
tags: []
sources: []
id: L918
statement: |
  For the shortcut map T(x)=(3x+1)/2 at odd positive x and T(x)=x/2
  at even positive x, fix integers k>=3, d>=1 and B>=2. There is no
  map R from positive integers to N^d whose j-th coordinate is a real
  polynomial P_(j,r)(x) selected by r=x modulo 2^k, and which strictly
  decreases in lexicographic order on every nonhalting guarded step
  x->T(x), meaning x>1 and v_2(x+1)<=B. The same nonexistence holds
  if descent is required only for x beyond any fixed threshold.
  The guard is a local step condition, not a restriction to orbits
  whose entire futures obey the cap. [map: shortcut T; depth v_2(x+1)]
status: proved
tier: 0
lean: Collatz.L918.claim
depends_on: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T07:01:59Z
---

# theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_proof|_proof]]: An actual expanding 110 block returns to its residue; eventual
increase of the first nonconstant polynomial contradicts descent.

[[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/evidence/_index|evidence/]]: Entry point for the shared exact SAT evidence, with the
claim-specific proof and finite-check limitations stated on its card.

***

## Significance and scope

This rejects the fixed-residue polynomial extension of the depth-one
value rank in the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests|interpretation tests]].
It allows any finite degree, dimension and binary modulus of the stated
form. It does not cover arbitrary word-dependent ranks or a rank defined
only on a hypothetical divergent component. The positive examples are
finite guarded segments, not divergent counterexamples.

The proof is analytic. Its finite 110-family grid is a control, not
an extrapolation to the theorem.

## Proof

[[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_proof|The author-recorded proof]] gives the complete argument and its scope.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/evidence/main.py
```

This entry point runs the shared exact SAT checks. Its
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|coverage record]] separates
the rational certificate from finite controls and written proofs.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named
in the `lean:` field, `Collatz.L918.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and
no other independent review is asserted, so the card stays
author-recorded (tier 0).

## Roadmap

Nothing in this statement remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|all-depth SAT sketch]] retains the
separate termination or divergence-exclusion construction.
