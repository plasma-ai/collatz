---
name: theory/g1_tower/L10581_proportional_gap_sparse_flat_tail
desc: "A sparse scalar tail cannot shield a nonzero constant from the exact theta denominator."
tags: []
sources: []
id: L10581
statement: "For the direct proportional-gap sources at a in {3,5}, eta=+/-1, suppose integral degree-d inputs with d=o(h^2) satisfy the five formal equations and have scalar output F0=C+sum_(ell in S_h)b_ell u^ell, with C a nonzero integer and ell>0. If |S_h|=O(h^(1-delta)) for some fixed delta>0, then log2|C| and the total input log2 one-norm are at least (127/72)log2(a)h^2-o(h^2). Thus a subquadratically priced FLAT supplier must have at least h^(1-o(1)) nonzero tail coefficients. This does not exclude a general tail."
status: proved
tier: 0
depends_on: ["L10563", "L10572", "L10577"]
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T23:27:46Z
---

# theory/g1_tower/L10581_proportional_gap_sparse_flat_tail

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10581_proportional_gap_sparse_flat_tail/_proof|_proof]]: A sparse scalar tail cannot shield a nonzero constant from the exact theta denominator.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent review, fixed-tape exclusion, or strict-keystone classification is asserted.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the sources and formal contact]], [[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies coefficientwise integrality with the complete normalizer]], and [[theory/g1_tower/L10577_proportional_gap_flat_denominator/_index|L10577 supplies the exact triangular theta coefficient and denominator]].

[[theory/g1_tower/L10581_proportional_gap_sparse_flat_tail/_proof|The proof]] gives the precise argument, controls and limits.

## How to verify

Read the proof and its named premises. Run the complete finite suite from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --flat-lattice-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes the exact inputs and arithmetic. Finite checks do not certify an asymptotic supplier.

## Roadmap

The stated auxiliary result is complete at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] retains the cofinal nonzero-constant height requirement.
