---
name: theory/models_computation/pair_trace/L7805_source_age_finite_certificate
desc: "A complete-source enclosure verifies the source-age Bellman inequality at 800 edges and all noncyclic inputs through 513 times 2^256."
tags: []
sources: []
id: L7805
statement: |
  For the explicit f_A of L7804, f_A(Tx)>=g(x)^8 f_A(x)
  holds at every noncyclic positive input x<=513*2^256. It also holds
  at every endpoint in the union U_512 of the complete orbits of the
  original sources 1 through 512, including the cycle inputs 1 and 2.
  That union has 800 distinct inputs, maximum 19682, and 18556
  source/first-hit terms. Its 800 inequalities are certified for the full
  infinite f_A by rational enclosures and an omitted-source bound.
  This does not decide unknown cycles outside U_512, complete any new
  source orbit, or prove the global Bellman assertion.
status: proved
tier: 0
depends_on: [L7804]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7805_source_age_finite_certificate

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7805_source_age_finite_certificate/_proof|_proof]]: Proof of L7805: A complete-source enclosure verifies the source-age Bellman inequality at 800 edges and all noncyclic inputs through 513 times 2^256.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L7804_source_age_transfer/_index|L7804 gives the exact candidate, first-hit comparison, and noncyclic new-source term]].

## Verification

Read the statement and its proof with their scope restrictions. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence preserves exact finite witnesses and omitted-source bounds]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish an infinite Bellman inequality or an
asymptotic no-divergence assertion.

## Roadmap

The stated result is proved at tier 0. The global source-age Bellman assertion remains open; this claim does not prove no divergence. The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch locates that open step]].
