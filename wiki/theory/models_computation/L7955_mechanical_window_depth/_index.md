---
name: theory/models_computation/L7955_mechanical_window_depth
desc: |
  L7955: literal one-odd mechanical paths have a polynomial depth bound; their plus-sign states consequently remain a fixed fraction of the original endpoint for sufficiently large endpoints.
tags: []
sources: []
id: L7955
statement: |
  Fix odd a>=3 and c in {-1,1}. In inverse order start at a positive
  integer y with two odd steps, then q blocks of lengths
  e_i=floor(i*L)-floor((i-1)*L), L=log2(a), each containing one odd
  inverse step. Assume every step is native and every subsequent value
  is positive and less than y. Put K=min{j>=1:a^j>=y}, t=floor(L),
  beta=L-t, r=ceil(K*beta), and B_K=t^(K-r)*(t+1)^r. Then
  q<=K-1+(K+1)*B_K, hence q=O_a(y^delta*log(y+1)), where
  delta=((1-beta)*log(t)+beta*log(t+1))/log(a)<1. For c=1 every
  nonempty inverse-prefix value exceeds 4*y/a^3-a^2*(q+2)/4;
  therefore every state is at least 2*y/a^3 for all sufficiently large y,
  uniformly over this family. For a=3, delta=1-1/log2(3).
status: proved
tier: 0
depends_on: [L7952]
created: 2026-10-27T16:26:47Z
updated: 2026-10-27T16:36:33Z
---

# theory/models_computation/L7955_mechanical_window_depth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7955_mechanical_window_depth/_proof|_proof]]: Proof of L7955, with its hypotheses, controls and exact limitations.

***

**Dependency roles.**
[[theory/models_computation/L7952_guarded_mechanical_blocks/_index|L7952]]
supplies the guarded family and its bounded pure-height range. The
[proof](_proof.md) adds window-code injection at the original endpoint.

**Standing.** Author-recorded proof, tier 0; no independent or formal
verification. This closes only a polynomial restricted-family estimate.

**How to verify.** Read the proof and run the
[[research/record_depth_duality/evidence/_index|finite research evidence]],
which checks all relevant windows on the retained minimizing paths for
both signs at three and the plus sign at five.

## Roadmap

The polynomial bound and its restricted large-minimum consequence are
proved. Eventual exponential growth of the least endpoint remains open.
[[research/record_depth_duality/guarded_maps|Full phase-dependent maps]]
retain every correction for that next estimate. They have no proved
coverage bridge to all wide paths.
