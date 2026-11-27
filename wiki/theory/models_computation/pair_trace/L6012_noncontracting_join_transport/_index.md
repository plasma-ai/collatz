---
name: theory/models_computation/pair_trace/L6012_noncontracting_join_transport
desc: "An improving noncontracting joining head transports the first coefficient contraction exactly; maximizing heads are prefix-optimal and have a finite source pool on an NE orbit."
tags: []
sources: []
id: L6012
statement: |
  For the positive shortcut 3x+1 map, write x_t=T^t(n),
  A_t=3^O_t/2^t, L_t=x_t/A_t and S(n)=min{t>=1:A_t<1},
  allowing infinity. Suppose t<S(n), T^M(y)=x_t for a positive
  integer y, and the joining head has clock k=3^P/2^M>A_t
  and every prefix clock at least one. Put gamma=k/A_t and
  sigma=min{u>=t:A_u<1/gamma}, allowing infinity. Then
  y<L_t, S(y)=M+sigma-t>=M+S(n)-t, and for every v>=0,
  A_(M+v)(y)=gamma*A_(t+v)(n) and
  L_(M+v)(y)=L_(t+v)(n)/gamma. Also (3/2)^P>A_t.
  Every prefix of a head attaining kappa(x), as defined in L6008,
  itself attains kappa at its endpoint, including the empty prefix.
  If n is NE (S(n)=infinity), every attaining improvement is an
  NE positive source below the finite completion L(n). On this NE
  orbit, the ratio kappa(x_t)/A_t is eventually constant. It is identically one
  exactly when n minimizes completion among its positive joining
  sources. No effective bound on the last first entrance is asserted.
status: proved
tier: 0
depends_on: [L6000, L6001, L6008]
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:20:19Z
---

# theory/models_computation/pair_trace/L6012_noncontracting_join_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_proof|_proof]]: Affine transport, prefix optimality, and finite source stabilization for actual noncontracting joins.

[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence/_index|evidence/]]: Exact guarded join transport, all-length small-endpoint maxima, and finite positive and negative map controls.

***

The [proof](_proof.md) transports actual orbits. In particular, a
constructed maximizing improvement on an NE backbone already has an
NE source; its use requires no separate membership decision procedure.
The result restricts an improving head without constructing one.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies attainment and the noncontracting-prefix property]].
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 makes an NE positive orbit divergent]], and
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds its reciprocal carry and hence its real completion]].

## Verification

Author-recorded, tier 0, without independent review or formalization.
The [exact evidence](evidence/_index.md) checks the long heads at
122 and 767, a contracting-head counterexample, the 27/31 distinction,
the 39-symbol witness, and a deep initial-run witness. It does not
establish the universal existence of a gain.

## Roadmap

The stated transport is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order|source-order construction]]
separates comparison of potential sources from the missing first-gain
supplier.
