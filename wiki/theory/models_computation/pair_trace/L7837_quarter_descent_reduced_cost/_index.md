---
name: theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost
desc: "A complete quarter descent transmits one reduced cost and explicit nonnegative physical-guard corrections."
tags: []
sources: []
id: L7837
statement: |
  For canonical complementary prices of L7829 in the FULL noncyclic
  cap-64 model, put d_r=e_r-p_r. If active r is divisible by four and
  s=S(r)<=N, let t_0=r/4<t_1<...<t_m=s be the actual own-record chain
  from r/4. Then e_r=sum_(i<m)h_(t_i)(r)^2 d_(t_i)+C_r, where C_r
  is the explicit nonnegative history-guard correction in the proof.
  At most one d_(t_i) is positive. At N=512, p_188=d_47/16>0 and
  p_380=d_95/16>0 although U_47=p_47=U_95=p_95=0. Thus a zero
  price at an arbitrary later active point does not kill an earlier price.
status: proved
tier: 0
depends_on: [L7829]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost/_proof|_proof]]: Complete argument and precise limits for L7837.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 supplies canonical complementary prices and prefix-monotone physical columns]].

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
