---
name: theory/models_computation/pair_trace/L7804_source_age_transfer
desc: "Source-dependent first-hit ages give unconditional coercivity and an exact renewal demand for the trace Bellman inequality."
tags: []
sources: []
id: L7804
statement: |
  For each positive integer y, let q_y(0)=1, 0<=q_y(t+1)<=q_y(t)<=1,
  and q_y(t)->0. Define f_q(x)=x^(-2) sum_(y hits x)
  h_x(y)^2 q_y(tau_x(y)) and Phi_q=f_q^(-1/4). Then
  x^(-2)<=f_q(x)<=zeta(2), f_q(x)->0, Phi_q(x)<=sqrt(x), and
  sum_y Phi_q(y)/y^2<=zeta(3/2), without assuming no divergence.
  For A_y=2^y and q_y(t)=A_y/(A_y+t), put
  D_A(x)=sum_(y hits x) h_x(y)^2 A_y/[(A_y+tau)(A_y+tau+1)],
  d_A=D_A/x^2. At every noncyclic input x, with z=Tx,
  f_A(z)=g(x)^2(f_A(x)-d_A(x))+B_A(x), where B_A is the normalized
  aged contribution of sources hitting z but not x and B_A>=1/z^2.
  Consequently trace Bellman is equivalent there to
  g(x)^2 d_A(x)<=B_A(x)+(g(x)^2-g(x)^8)f_A(x).
  For even x with x/2 not congruent to 2 modulo 3 this is exactly
  D_A(x)<=4. The global inequality is not established.
status: proved
tier: 0
depends_on: [L7800, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:55:19Z
---

# theory/models_computation/pair_trace/L7804_source_age_transfer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7804_source_age_transfer/_proof|_proof]]: Proof of L7804: Source-dependent first-hit ages give unconditional coercivity and an exact renewal demand for the trace Bellman inequality.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800 supplies positive-source domination]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 is used only for the conditional no-divergence conclusion]].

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
