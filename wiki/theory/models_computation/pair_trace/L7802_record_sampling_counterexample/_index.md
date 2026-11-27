---
name: theory/models_computation/pair_trace/L7802_record_sampling_counterexample
desc: "The actual record pair 27 and 82 defeats unit-factor sampling by the all-depth conditional Green mean at endpoint 4616."
tags: []
sources: []
id: L7802
statement: |
  For the Green function and conditional means of L7801, let
  Gamma_record(x) count only first-hit source paths whose earlier states
  are strictly below x. The actual sources 27 and 82 first hit 4616
  at time 45 with clocks c=3^33/2^45 and c/3. Consequently
  Gamma_record(4616)>=c^(3/2)+(c/3)^(3/2)>2367, whereas
  J_8(4616)<=455320354935587/200000000000<2277.
  Since 3^7<=4616<3^8, this refutes Gamma_record(x)<=J_(k(x))(x).
  It does not refute a bound with an arbitrary constant or a qualitative
  normalized tail bound.
status: proved
tier: 0
depends_on: [L7801]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7802_record_sampling_counterexample

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7802_record_sampling_counterexample/_proof|_proof]]: Proof of L7802: The actual record pair 27 and 82 defeats unit-factor sampling by the all-depth conditional Green mean at endpoint 4616.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L7801_ternary_green_boundary/_index|L7801 defines the all-depth Green function and its exact conditional means]].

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
