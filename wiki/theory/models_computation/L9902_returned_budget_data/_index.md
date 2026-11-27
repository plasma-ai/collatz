---
name: theory/models_computation/L9902_returned_budget_data
desc: "Two literal returns obstruct the current-run and single-energy nonlinear observations without independent endpoint realizers."
tags: []
sources: []
id: L9902
statement: |
  On run boundaries n=2 mod 4, n>2, let n=2^(k+1)u-2,
  s=v2(3^k u-1), a=3^k, b=2^(k+s), Delta=(a-b)u+2^s-1,
  and d_exp=v2(Delta) when a>b and zero otherwise. Let B_p count odd
  ternary truncations of binary length at least three with weight
  (length-1)^p, p=0,1. A 50-step literal unit path from 2018 to 1154
  returns (q,H,b0,b1,b10,k,s,d_exp,B0,B1). Independently, a 25-step
  literal unit path from 5282 to 6794 returns (q,H,b0,b1,b10,Q0), with
  Q0=31. Hence no function or fixed finite lexicographic tuple of either
  respective observation, on those even sources, strictly decreases on
  all native unit edges. Full unguarded v2(Delta) and Q1 are not returned
  by the respective examples.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9902_returned_budget_data

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9902_returned_budget_data/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its
exact scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. The result does not prove the Collatz conjecture.

## Verification

The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|shared exact evidence]]
recomputes the actual integer inputs and every required certificate.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py
```

The relevant components are `hinges`, `diagnostics`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
