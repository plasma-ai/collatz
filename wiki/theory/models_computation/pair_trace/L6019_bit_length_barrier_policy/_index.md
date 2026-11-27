---
name: theory/models_computation/pair_trace/L6019_bit_length_barrier_policy
desc: "An exact positive integer defeats a completion-search horizon of twice its bit length; coupled endpoints also certify the original source's descent at time 46."
tags: []
sources: []
id: L6019
statement: |
  For every positive odd integer N, t>=1 with A_s(N)>=1
  for all s<=t, and odd integer Y with N<Y<L_t(N),
  there is an integer 0<=h<=2*bit_length(N) such that A_h(Y)<1,
  L_h(Y)>=L_t(N), or J_h(Y)>=J_t(N).
  Here T is the positive shortcut 3x+1 map,
  A_h(z)=3^O_h(z)/2^h, L_h(z)=T^h(z)/A_h(z),
  J_h(z)=(T^h(z)+1)/A_h(z), and
  bit_length(N)=1+floor(log_2 N).
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6019_bit_length_barrier_policy

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_refutation|_refutation]]: CRT fixes long odd side extensions, while a coupled endpoint identity forces an original descent; exact first stopping times refute only the stated forward cutoff.

[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence/_index|evidence/]]: Exact CRT witness inputs and prefix replays refute the stated height cutoff while certifying original descents.

***

The [refutation](_refutation.md) keeps the fixed integers
\(N=28832200739412987\), \(Y=N+4\), and target time 44.
The proposed horizon is 110; the first side stopping event
is at 116. The original orbit already descends at time 46.

## Verification

Author-recorded refutation, tier 0. The [evidence](evidence/_index.md)
reconstructs five exact CRT witnesses and checks every prefix
up to its first stopping event, together with the coupling and
the original descents. No independent review or formalization.

## Roadmap

The specified forward policy is false. This does not refute a
different growing horizon, longer incoming-conductor search,
or a construction using original and side survival together.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|The joint-survival construction remains open]].
