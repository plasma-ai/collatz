---
name: theory/g1_tower/L11051_finite_rank_moment_replacement
desc: "A rational recurrence matching the first Gaussian moments gives a global rank bound and bounds the original degree after complete-head multiplication."
tags: []
sources: []
id: L11051
statement: |
  Let Q=q^-4 with q=2^10/3^8, let r>=1 be an integer, and initially set
  w_k=Q^binom(k,2) for0<=k<2r. There are unique rational c_0,...,c_(r-1)
  with w_(k+r)=sum_(j=0..r-1)c_j w_(k+j) for0<=k<r.
  Extend w by this recurrence for all k>=r. Every Hankel matrix of w
  has rank at most r. Hence for every N>r and a>=0, and every rational
  affine family H_k(X)=27X+b_k, the polynomial
  det(w_(a+i+j)H_(a+i+j)(X)) has degree at most r, or is zero.
  No general nonzero or positive-root assertion for the resulting
  family is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11051_finite_rank_moment_replacement

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11051_finite_rank_moment_replacement/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11051_finite_rank_moment_replacement/_proof|proof]] has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated moment-replacement rank and degree bounds are closed at author standing (tier 0; no independent review or Lean formalization). Closing the cofinal gain, content, and original-height obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] remains open.
