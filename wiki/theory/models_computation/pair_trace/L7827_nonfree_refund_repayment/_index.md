---
name: theory/models_computation/pair_trace/L7827_nonfree_refund_repayment
desc: "Nonfree sibling charges and repeated odd-input slack repay at the same original source past maximum."
tags: []
sources: []
id: L7827
statement: |
  Use the LP or FULL paid allocation of L7826 on a finite noncyclic record
  chain r_0=n,...,r_J=z. Set P_0=1 and
  P_j=P_(j-1) g_(r_j)^6 kappa_(r_(j-1))^2. Group every sibling charge and
  nonrecord-input slack charge by its original source y and earlier physical
  maximum H_y. If H_y<z, its later marked arrival through the other parent
  H_y at S(H_y) repays all these normalized charges. Distinct sources use
  distinct marked terms. The total terminal outstanding charge of one source
  is at most y^(-2), and
  W_z/z^2 >= P_J W_n/z^2 - sum_(outstanding y) charge_y(z).
  Outstanding sources are characterized by H_y>=z, not y>=z. On a
  hypothetical infinite noncyclic record chain their sum tends to zero by
  dominated convergence, while L6000 retains a positive initial boundary.
  This conditional accounting identity is not a refutation of paid coercivity
  or of L529 and gives no rate for the previous-maximum tail.
status: proved
tier: 0
depends_on: [L6000, L7826]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7827_nonfree_refund_repayment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7827_nonfree_refund_repayment/_proof|_proof]]: Argument and exact scope for L7827.

***

The proof is author-recorded at tier 0; no independent review or formal verification is claimed. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/assets/carry_width_reading/subject/wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on the same distinct positive prefix]]; [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 defines the finite original-source polytope and physical census]].

## Verification

Read the statement, its argument and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence coverage]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The finite witnesses use exact rational arithmetic; they do not prove the
zero-limit assertion or no divergence.

## Roadmap

[[research/spine_potential/reachable_pair_potential/paid_escape|The paid escape construction]] and the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch]] state the remaining uniform
arithmetic obligation. The target is still L529.
