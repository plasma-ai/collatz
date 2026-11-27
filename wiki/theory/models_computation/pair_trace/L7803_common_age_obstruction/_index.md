---
name: theory/models_computation/pair_trace/L7803_common_age_obstruction
desc: "No common nonincreasing age discount tending to zero supplies a global inverse-square first-hit Bellman potential."
tags: []
sources: []
id: L7803
statement: |
  Let q:N_0->[0,1] satisfy q(0)=1, q(t+1)<=q(t), and q(t)->0.
  For any theta>0, the positive finite function
  Phi(x)=[x^(-2) sum_(y hits x) h_x(y)^2 q(tau_x(y))]^(-theta)
  cannot satisfy g(x)^2 Phi(Tx)<=Phi(x) at every positive integer.
  This excludes this common-age squared-clock class only, not schedules
  depending on the original source or arbitrary nonlocal potentials.
  The particular q(t)=1/(1+t) already fails at the actual even edge
  4616->2308, witnessed by source 27 alone.
status: proved
tier: 0
depends_on: [L7800]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7803_common_age_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7803_common_age_obstruction/_proof|_proof]]: Proof of L7803: No common nonincreasing age discount tending to zero supplies a global inverse-square first-hit Bellman potential.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800 supplies exact first-hit clocks and positive-source domination]].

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
