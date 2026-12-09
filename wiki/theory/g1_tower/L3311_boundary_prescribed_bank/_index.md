---
name: theory/g1_tower/L3311_boundary_prescribed_bank
desc: |
  Positive sparse nonliteral sources can preserve a finite literal prefix,
  one integer bank and the exact dyadic boundary value minus one simultaneously.
tags: []
sources: []
id: L3311
statement: |
  Let 0=p_0<p_1<... be integers with Delta_j=p_(j+1)-p_j tending
  to infinity and Delta_j=o(p_j). Fix an odd integer a>=3, an integer
  d>=1 and m>=0. There exist a positive odd integer M and positive odd
  integers b_j, with b_j=1 for j<m and b_j>=3 for j>=m, such that
  Phi(z)=sum_(j>=0)2^j b_j z^p_j has radius of convergence exactly 1,
  is nonrational over Q(z), and has dyadic values
  Phi_2(2/a)=-a^d M and Phi_2(1)=-1. Its coefficient at p_j has
  valuation exactly j, and v2(1+sum_(j<k)2^j b_j)=k for every k>=0.
  When m=0, any prescribed positive odd M with -a^d M=1 modulo 4
  is permitted. Thus f=z^d Phi has dyadic value -Y at 2/a for the
  same ordinary positive integer Y=2^d M. For a=3 these sources fail
  the literal reset rule despite preserving its boundary identity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:10:23Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3311_boundary_prescribed_bank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3311_boundary_prescribed_bank/_proof|_proof]]: Sparse polynomials vanishing at the bank point correct the boundary value one dyadic digit at a time, while a positive coefficient margin absorbs every subtraction.

[[theory/g1_tower/L3311_boundary_prescribed_bank/evidence/_index|evidence/]]: Exact tests of both values, finite literal prefixes, correction bits, positive coefficients and the seed-seven bank.

***

**Standing.** Author-recorded, tier 0; no independent review is claimed.
The infinite construction is proved in the [proof](_proof.md). The finite
[evidence](evidence/_index.md) checks its arithmetic identities, rather
than serving as a substitute for that construction.

This strengthens the scope control in
[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/_index|L3310]].
The exact boundary identity Phi_2(1)=-1 is a consequence of the literal
reset rule, but adding it to positivity, sparse support, the valuation
clock, real convergence and formal nonrationality still permits a fixed
positive integer bank. Even the valuation of every finite boundary
partial sum agrees with that of the literal source.

For example a=3,d=3,M=1 retains the original bank Y=8. The constructed
series is not the seed-seven reset word. Its nonzero coefficient
valuations would force G_j=j and g_j=1 in the literal identity
c[p_j]=(2^g_j-1)2^G_j, hence b_j=1 for all j. Instead b_m>=5.
Neither an actual H1 orbit nor a counterexample to L527 is claimed.

The remaining distinction is pointwise: in the literal unit-gap source,
1+sum_(j<k)c[p_j] equals 2^k as an ordinary integer. In this construction
it equals 2^k times a positive odd carry, which is greater than one
after the first defect. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope|source arithmetic gap]]
therefore survives the boundary-value repair.

## How to verify

Read the positive-margin induction and the convergent correction series.
From the repository root run:

    uv run --no-sync python wiki/theory/g1_tower/L3311_boundary_prescribed_bank/evidence/main.py

## Roadmap

The stated boundary-preserving nonliteral bank construction is closed at author standing (tier 0; no independent review or Lean formalization). Exploiting the pointwise literal partial-sum identity $1 + \sum_{j<k} c[p_j] = 2^k$ in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope|the full-source arithmetic argument]] remains open.
