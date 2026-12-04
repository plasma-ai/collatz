---
name: theory/models_computation/pair_trace/L7840_return_power_contraction_failure
desc: "Actual first-high-hit return trees defeat every endpoint power in the averaged exponent window and fixed loss per return."
tags: []
sources: []
id: L7840
statement: |
  For the unaged original trace on an actual first-high-hit exit graph,
  M(v)=b(v)+sum_(u->v)M(u) and F(v)=B(v)+sum_(u->v)eta(u,v)F(u),
  eta(u,v)=(u h_v(u)/v)^2. There are actual 3x+1 columns at cuts
  N=2^20 and 2^24, H=N^(3/2), whose relative incoming mass against
  w_alpha(u)=u^-alpha exceeds 6.84 and 7.31 respectively for every
  alpha in [1,2]. Thus those powers do not give pointwise return
  contraction. For every 1<A<log2(3), actual returning excursions
  subsequently climbing above N^A have trace multiplier approaching one;
  no fixed positive loss per such return is possible. These conclusions
  do not refute a full-history weight, a return-resolvent bound,
  fixed-source coercivity, or a contraction specific to A=2.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7840_return_power_contraction_failure

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7840_return_power_contraction_failure/_proof|_proof]]: Complete argument and precise limits for L7840.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
