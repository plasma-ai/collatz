---
name: theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion
title: "A bounded single even detour cannot pay the original price"
desc: "On the separation family, the pure odd inverse chain and every one-even-block inverse word with at most 4096 doublings exceed the original source."
id: L8245
statement: >-
  On every positive separation source of L8244, let X_s=9^s U-1, Y=5+4^s U and n be the unchanged original source. Every positive native ancestor of X_s obtained either by only inverse O steps, or by b inverse O steps, e inverse E steps, then a inverse O steps with a,b>=0 and 1<=e<=4096, exceeds n. Inverse O is x -> (2x-1)/3 when a positive odd integer, and inverse E is x -> 2x. The pure odd minimum is Y-6>n. The even-detour proof is uniform in s,U,a,b and uses the exact valuation check over every even e in [2,4096]; it excludes neither longer even detours nor multiple interleaved even blocks.
status: proved
tier: 0
depends_on: [L8244]
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# A bounded single even detour cannot pay the original price

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8245_bounded_inverse_detour_exclusion/_proof|_proof]]: Exact prices exclude the pure odd inverse chain and every single even detour of length at most 4096 on the separation family.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** On every positive separation source of L8244, let X_s=9^s U-1, Y=5+4^s U and n be the unchanged original source. Every positive native ancestor of X_s obtained either by only inverse O steps, or by b inverse O steps, e inverse E steps, then a inverse O steps with a,b>=0 and 1<=e<=4096, exceeds n. Inverse O is x -> (2x-1)/3 when a positive odd integer, and inverse E is x -> 2x. The pure odd minimum is Y-6>n. The even-detour proof is uniform in s,U,a,b and uses the exact valuation check over every even e in [2,4096]; it excludes neither longer even detours nor multiple interleaved even blocks.

**Conventions.** All original price, ternary valuation, and positivity hypotheses
are those of L8244. The bound 4096 applies only to the length of the
single even inverse block; no bound is placed on s, U, a or b.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Dependency roles.** [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|L8244 supplies the actual separation family and its unchanged source price]].

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

[[research/models_computation/relational_induction/paired_refill/evidence/_index|The exact evidence specification]]
distinguishes finite word certificates and calibrations from the mathematical
arguments that establish the unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research explains the remaining coverage and trace problem; this card
asserts no solution of that problem.
