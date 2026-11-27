---
name: theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier
desc: "No uniform one-edge rank potential consists of logarithmic height and finitely many ternary credits and binary fuels."
tags: []
sources: []
id: L9008
statement: |
  Fix q>9/8. There is no real-valued function on the positive integers
  F(x)=log_q(x+1)+h(x)+sum_(a in A) alpha_a v3(x-a)
  -sum_(b in B) beta_b v2(x-b), with h bounded, finite sets of rational
  centers A subset Z_3 and B subset Z_2, no positive integer centers,
  and positive real alpha_a,beta_b, such that F(z)>=F(n)+1 on every
  positive literal primitive edge of L9003. Empty center sets are allowed.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier/_proof|_proof]]: Proof of L9008.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 fixes literal primitive edges]].
This strengthens the failure of a bounded correction to logarithmic
height without asserting that every source-dependent invariant fails.
The [[research/spine_potential/paid_excursion/primitive_rank/certificates|certificate comparison]] gives native
positive witnesses for the centers -1 and -5 and compares digit charges.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
