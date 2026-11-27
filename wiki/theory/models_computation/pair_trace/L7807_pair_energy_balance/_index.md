---
name: theory/models_computation/pair_trace/L7807_pair_energy_balance
desc: "The square of endpoint clock sums obeys an exact source-pair gain and positive-carry loss identity."
tags: []
sources: []
id: L7807
statement: |
  Let s_M(x)=sum_(T^M(y)=x)c_M(y)/x and Pi_M=sum_x s_M(x)^2.
  Then Pi_M is finite, dominates the normalized inverse-square trace H_M,
  and Pi_(M+1)-Pi_M equals
  2 sum_(u odd)g(u)s_M(u)s_M(3u+1)
  minus sum_(u odd)(1-g(u)^2)s_M(u)^2.
  The identity retains original source pairs, including synchronous
  partners n and 3n+1; it supplies no bound uniform in M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7807_pair_energy_balance

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7807_pair_energy_balance/_proof|_proof]]: Proof of L7807: The square of endpoint clock sums obeys an exact source-pair gain and positive-carry loss identity.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

The [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|fixed-source trace of L7552 is the diagonal part]]; the identity itself follows directly from guarded one-step transport.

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
