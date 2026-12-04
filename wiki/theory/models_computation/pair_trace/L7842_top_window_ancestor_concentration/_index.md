---
name: theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration
desc: "A divergent fixed integer orbit forces a top-window endpoint with at least N^(21/25) original ancestors, using the stated single-target literature theorem."
tags: []
sources: []
id: L7842
statement: |
  For T(n)=n/2 on even n and (3n+1)/2 on odd n, let
  W_N={p positive odd:(2N-1)/3<p<=N} and let pi_p(N) count distinct
  positive sources y<=N whose orbit visits p. Using Krasikov-Lagarias
  Theorem 6.1 in its single-target form, an unbounded positive integer
  T-orbit implies that for every sufficiently large integer N there is
  a noncyclic p_N in W_N with pi_p_N(N)>=N^(21/25).
  The threshold depends on one fixed anchor, not on a changing source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_proof|_proof]]: Complete argument and precise scope for L7842.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the complete proof, including its finite and imported dependencies.
The [[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/_index|exact counting evidence states its checked scope and reproduction command]].
It does not establish the open uniform estimates.

## Roadmap

The stated intermediate claim is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/boundary_counts/_index|counting sketch identifies the remaining future-incidence and merger-charge bounds]].
L529 remains open.
