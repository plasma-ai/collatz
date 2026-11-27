---
name: theory/models_computation/pair_trace/L6016_shifted_completion_comparison
desc: "Monotone ordinary and shifted completions exclude entire improving heads; an existing gain gives a stronger bound on maximizing sources."
tags: []
sources: []
id: L6016
statement: |
  For the positive shortcut 3x+1 map and a positive integer n,
  put x_t=T^t(n),
  A_t=3^O_t/2^t, L_t=x_t/A_t and J_t=(x_t+1)/A_t.
  Counts are odd-step counts, times are nonnegative integers,
  and kappa(x) is the maximum clock over actual positive
  integer heads into x, including the empty head.
  For every positive integer y and 0<=c<=1,
  F_c(h;y)=(T^h(y)+c)/A_h(y) is nondecreasing in h.
  If T^M(y)=x_t and k=A_M(y)>A_t, then
  F_c(h;y)<F_c(t;n) for every h<=M.
  Every actual head into x has k(y+1)<=x+1.
  If an actual head into x_t has relative clock g=k/A_t,
  every source y of a head attaining kappa(x_t) satisfies
  y<=L_t/g and y+1<=J_t/g.
  In particular every endpoint through time 39 of
  N=1065252552699+2^39*j, for every fixed integer j>=0,
  has an attaining source at most N; at time 39 every
  attaining source is strictly smaller than N.
status: proved
tier: 0
depends_on: [L6008, L6012]
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6016_shifted_completion_comparison

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_proof|_proof]]: Exact completion increments, gain-aware source bounds, and finite equations prove all-length exclusions on fixed integer progressions.

[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/evidence/_index|evidence/]]: Exact finite certificates for monotone completion exclusions, the stated 39-bit source progression, incoming guards, and control maps.

***

The [proof](_proof.md) gives comparisons across all head lengths,
with exact binary progression certificates. A constructed lower
bound on the maximum clock can settle source order without
rejecting every weaker improvement.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies attainment over positive integer sources]].
[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|L6012 makes every prefix of an attaining head noncontracting]].
These facts turn the completion comparisons into source-order
certificates. They supply no first strict gain.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks the
39-bit certificate, nine ordinary completion certificates, exact
incoming guards, and the two control maps. There is no independent
review or Lean proof.

## Roadmap

The stated comparisons and family certificate are proved.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|The construction page separates them from the open first-gain supplier]].
[[theory/models_computation/pair_trace/L6015_noncontracting_source_order/_index|Universal source order remains open]].
