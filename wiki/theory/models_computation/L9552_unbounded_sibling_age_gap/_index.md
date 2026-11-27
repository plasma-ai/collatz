---
name: theory/models_computation/L9552_unbounded_sibling_age_gap
desc: "Full maximal dyadic escaping forests have arbitrarily unequal native sibling heights while their local height ratio stays bounded."
tags: []
sources: []
id: L9552
statement: |
  For every n>=1 put v=32*3^n-1, u=3v+1 and let Y be the
  smallest power of two greater than u. Both v and u lie in the full
  native plus-three escaping forest below Y, have the same forward
  image, and satisfy h_Y(v)>=n and h_Y(u)=0, while 3<Y/v<7.
  Thus no fixed delta>0,b can give h_Y(other)>=delta*h_Y(deeper)-b
  for every native sibling pair at all sufficiently large dyadic cuts.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9552_unbounded_sibling_age_gap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9552_unbounded_sibling_age_gap/_proof|_proof]]: Full maximal dyadic escaping forests have arbitrarily unequal native sibling heights while their local height ratio stays bounded.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9552_unbounded_sibling_age_gap/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The counterfamily is complete. A pressure proof must account for the
age of a discarded sibling rather than compare siblings locally.
The [[theory/models_computation/L9550_unary_root_interval_cover/_index|original-root interval certificate]]
is a first exact component of that repair; the extension to pruned
images remains open.
