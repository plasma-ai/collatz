---
name: theory/models_computation/pair_trace/L7843_top_window_moment_consumer
desc: "A subcritical top-window ancestor moment, or a sufficient source-conditioned late-incidence moment, rules out divergence."
tags: []
sources: []
id: L7843
statement: |
  Use T,W_N,pi_p as in L7842 and let P_N be the noncyclic subset of W_N.
  If for fixed q>=1 and delta>0, sum_(p in P_N)pi_p(N)^q
  <=N^(21q/25-delta) at arbitrarily large N, then every positive integer
  T-orbit is bounded, with the literature dependency of L7842 retained.
  For k=floor(log2 N), Z=T^k[1,N], m_z=|{y<=N:T^k y=z}|,
  b_pz=1{the orbit of z visits p}, a_p=|{y<=N:first_hit(y,p)<k}|,
  ell_p=sum_z m_z b_pz, r_p=sum_z b_pz, g_qp=sum_z m_z^q b_pz,
  and R=max_p r_p, G_q=sum_p g_qp, one has pi_p=a_p+ell_p on P_N
  and sum_p ell_p^q<=sum_p r_p^(q-1)g_qp<=R^(q-1)G_q.
  For q=2 or q=3, a bound R^(q-1)G_q<=N^(21q/25-delta)
  at arbitrarily large N suffices for boundedness, using L7844's early bound.
  Empty sums and an empty maximum R are zero; the zero-support Holder term is zero.
status: proved
tier: 0
depends_on: [L7842, L7844]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# theory/models_computation/pair_trace/L7843_top_window_moment_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7843_top_window_moment_consumer/_proof|_proof]]: Complete argument and precise scope for L7843.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

Dependency roles: [[theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_index|L7842 forces divergent top-window concentration]]; [[theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_index|L7844 bounds the early q-moment]].

## Verification

Read the complete proof, including its finite and imported dependencies.
The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|exact counting evidence states its checked scope and reproduction command]].
It does not establish the open uniform estimates.

## Roadmap

The stated intermediate claim is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/_index|counting sketch identifies the remaining future-incidence and merger-charge bounds]].
L529 remains open.
