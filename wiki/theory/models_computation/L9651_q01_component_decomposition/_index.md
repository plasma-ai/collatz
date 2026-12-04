---
name: theory/models_computation/L9651_q01_component_decomposition
desc: "Native Q01 balance separates into cycle exclusion and a nonclosed path problem."
tags: []
sources: []
id: L9651
statement: |
  Let T(n)=(3n+1)/2^v_2(3n+1). A Q01 flow is a nonempty finite set S
  of distinct odd integers n>=5, with T injective on S and T(n)>3,
  whose input and output products, shifted-by-one products and sums agree.
  Let NC01 assert that a nonempty vertex-disjoint union of nonclosed
  native paths satisfying these same restrictions and balances exists.
  Then nonexistence of a Q01 flow is equivalent to L526 and not NC01.
  The three selected balances vanish on every cycle component; they impose
  no further restriction on the closed component.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9651_q01_component_decomposition

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9651_q01_component_decomposition/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

***

The [proof](_proof.md) gives the hypotheses, complete argument and limitations.

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean construction is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact author evidence]] checks the stated finite
reductions, retained sources and costs; it does not verify L526. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py
```

For the noncomputational parts, read the complete proof; finite replay does
not replace its unbounded argument.

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|combined sparse-supplier sketch]] retains the unresolved
ordinary-cycle case and the precise role of this result.
