---
name: theory/g2_divergence/L919_affine_prefix_rank_rigidity
desc: |
  At depth two every nonnegative additive affine cost of actual
  incoming prefixes that weakly decreases on all valid rewrites is
  invariant. An exact rational dual certifies all 127 rule slacks.
tags: []
sources: []
id: L919
statement: |
  Use the valid positive words and rules of L917 with B=2 and M=8.
  For each of the 40 labeled binary or ternary digit symbols (q,a),
  choose real A_(q,a), C_(q,a), and assign cost A_(q,a)*p+C_(q,a) at
  an exact positive incoming prefix p congruent to q modulo 8. Suppose
  each local digit cost is nonnegative on every such prefix. Let F(w)
  be the sum of these costs over the digits of a valid word, and suppose
  F is weakly nonincreasing on every valid local rewrite. Then F is
  unchanged on every such rewrite. Consequently no strictly decreasing
  rule can be obtained within this class, including for relative
  termination, and no finite lexicographic tuple of costs of this class
  can strictly decrease on every rewrite. The result allows all real
  coefficients and imposes no coefficient bound. It uses nonnegativity
  of each local cost, not merely of the total word cost.
  [map: L917 positive-word system at B=2]
status: proved
tier: 0
depends_on: [L917]
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T07:01:59Z
---

# theory/g2_divergence/L919_affine_prefix_rank_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L919_affine_prefix_rank_rigidity/_proof|_proof]]: Reduce weak affine-prefix descent to 207 homogeneous inequalities;
an exact nonnegative rational identity forces every rule drop to zero.

[[theory/g2_divergence/L919_affine_prefix_rank_rigidity/evidence/_index|evidence/]]: Entry point for the shared exact SAT evidence, with the
claim-specific proof and finite-check limitations stated on its card.

***

## Significance and scope

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests|affine-prefix test]] rejects an
additive rank that retains every actual prefix, rather than only the
represented integer. The 207 weak inequalities have 80 real variables.
The retained rational identity forces all 127 rule rows to vanish.
The computational certificate and its mathematical reduction together
establish the result; finite orbit grids do not establish it.

**Dependency roles.** [[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917 supplies the precise rules,
actual-prefix labels and valid positive language]] used by the cone.

Signed local costs with separately positive total, nonlinear costs,
refined labels, noncommutative matrices and restrictions by an infinite
future are outside this result.

## Proof

[[theory/g2_divergence/L919_affine_prefix_rank_rigidity/_proof|The author-recorded proof]] gives the complete argument and its scope.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L919_affine_prefix_rank_rigidity/evidence/main.py
```

This entry point runs the shared exact SAT checks. Its
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|coverage record]] separates
the rational certificate from finite controls and written proofs.

## Current standing

Proved, tier 0: author-recorded by Plasma AI.
No independent review or formalization is asserted.

## Roadmap

Nothing in this statement remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|all-depth SAT sketch]] retains the
separate termination or divergence-exclusion construction.
