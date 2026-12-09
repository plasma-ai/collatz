---
name: theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price
desc: "Every supplier confined to the 5,7,10 negative cycle remains unpaid throughout the first mixed odd run."
id: L8263
statement: "In the full native family of L8261, suppose the complementary state is source 9u+2 and original head u, with u odd and k+1=2^s w, s>=2, 4u+1=3^(s-1)w. Put b=v2(u+1). Through the next b source steps the native source word is the length-b prefix of (OEO)^infinity. At every one of its b+1 endpoints, among all positive integer incoming heads with a native word that is a finite contiguous segment of (OOE)^infinity, in any phase and including the empty word, the minimum is d=(16u+1)/3=4*3^(s-2)w-1. It satisfies d>=k>n, with equality d=k exactly when s=2. Consequently this entire unbounded cycle-word supplier class cannot pay the unchanged original source price. This excludes neither other interleavings nor later endpoints."
status: proved
tier: 0
depends_on: [L8261]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_proof|_proof]]: The exact signed carry and its finite ternary reserve determine every inverse cycle supplier.

[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence/_index|evidence/]]: Full native original-price witnesses, signed-carry replay, and complete inverse cycle chains in every phase.

***

The [proof](_proof.md) derives the source word from an auxiliary 3x-1
carry, and checks every phase and all allowable inverse lengths. Full
native provenance fixes the ternary reserve at v3(u+1)=1; replacing u
by a conveniently chosen independent integer would miss the obstruction.

**Dependency role.** [[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|L8261 supplies the original smaller head, the complete unpaid cylinder, and its complementary mixed state]].
This decides one attempted closing rule in
[[research/models_computation/relational_induction/guard_completion/_index|guard completion]].
The original-head certificate trace and suppliers outside this one cycle
remain available; neither complete relational induction nor Collatz is
refuted.

## Evidence and standing

The [evidence specification](evidence/_index.md) describes exact native
replays and exhaustive inverse-chain checks on five fixtures. The proof
supplies the unbounded quantifiers.

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/evidence/main.py
```

Verification is author-recorded, tier 0. There is no independent review
or Lean warrant.

## Roadmap

The stated unpaid-supplier obstruction for the 5,7,10 negative cycle is closed at author standing (tier 0; no independent review or Lean formalization). Constructing original-head certificate traces or suppliers outside this cycle in [[research/models_computation/relational_induction/guard_completion/_index|the guard-completion sketch]] remains open.
