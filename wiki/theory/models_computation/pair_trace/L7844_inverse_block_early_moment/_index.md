---
name: theory/models_computation/pair_trace/L7844_inverse_block_early_moment
desc: "A complete depth-12 inverse congruence census yields a 2^(8t/15) multiplicity bound and a subcritical logarithmic-horizon second moment."
tags: []
sources: []
id: L7844
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n.
  For every positive p and integer t>=0,
  |{y>=1:T^t(y)=p}|<=64*2^(8t/15).
  For N>=1, h=floor(log2 N), W_N={p odd:(2N-1)/3<p<=N}, and
  A_p=|{1<=y<=N:T^t(y)=p for some 0<=t<=h}|,
  sum_(p in W_N) A_p^q<=64^(q-1)(h+1)^q
  N^(1+(8/15)(q-1)) for every real q>=1. In particular the second
  moment is at most 64(h+1)^2 N^(23/15).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# theory/models_computation/pair_trace/L7844_inverse_block_early_moment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_proof|_proof]]: Complete argument and precise scope for L7844.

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
