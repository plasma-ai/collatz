---
name: theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision
title: "Complete two-odd-run supplier decision and an uncovered integer"
desc: "Complete two-odd-run supplier decision and an uncovered integer."
id: L8241
statement: >-
  For integers 1<n<=y, existence of a positive h<n reaching y by a native shortcut Collatz word with at most two maximal odd runs is decided by the finite valuation procedure in the proof, with no imposed word-length cap. In particular n=250581558296914367366284232263860340259817320288223214103093184211611 and y=294829390013030874386166831838002271320215332379942156162478081572056 have no such head. With B=EO(OOOOEOOOEEE)^5, they are an actual source and the B EOE continuation endpoint of the compound-refill family, with r=15 and w=2009236638047708855. No exclusion of three odd runs, other later endpoints or general co-orbiting is asserted.
status: proved
tier: 0
depends_on: [L8240]
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# Complete two-odd-run supplier decision and an uncovered integer

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision/_proof|_proof]]: Author proof of L8241, including its exact arithmetic scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Dependency role.**
[[theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_index|L8240 identifies the actual compound-refill residual used for the counterinstance]].

**Scope.** For integers 1<n<=y, existence of a positive h<n reaching y by a native shortcut Collatz word with at most two maximal odd runs is decided by the finite valuation procedure in the proof, with no imposed word-length cap. In particular n=250581558296914367366284232263860340259817320288223214103093184211611 and y=294829390013030874386166831838002271320215332379942156162478081572056 have no such head. With B=EO(OOOOEOOOEEE)^5, they are an actual source and the B EOE continuation endpoint of the compound-refill family, with r=15 and w=2009236638047708855. No exclusion of three odd runs, other later endpoints or general co-orbiting is asserted.

**Consumer.** [[research/models_computation/relational_induction/refill_calculus/_index|The refill calculus]] uses this result
at its displayed scope. Complete positive coverage and a decreasing trace
for relational induction remain open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py
```

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|The exact evidence specification]] distinguishes
finite certificates, algorithm oracles and calibrations of universal prose
proofs. Its default run includes every declared computational obligation.

## Roadmap

The displayed proposition is complete at author standing. The linked
research identifies the additional coverage and trace obligations; none is
asserted here.
