---
name: theory/g1_tower/L3661_proportional_gap_cofactor_cancellation
desc: Adjacent monic derivatives lose one degree with exact dyadic content and compatible-bank value.
tags: []
sources: []
id: L3661
statement: |
  For odd a>2, eta in {1,-1}, s>=0 and n>=1, let
  f_(n,s)=det(y_(i+10(s+j))(M))_(i,j<n)/det(A_(i+10(s+j)))_(i,j<n)
  in L3650's original bank, and Q_(n,s)=f'_(n+1,s)-(n+1)f_(n,s).
  Then Q_(n,s) has degree n-1 and its coefficient ideal over Z_2
  is exactly 2^(65s^2+141s) Z_2. Let Q*_(n,s) be its complete
  primitive integer polynomial. For 20|n and v2(n)<13,
  v2(Q*_(n,s)(rho))=T_n(s,...,s+n-1)+n/2+v2(n)-65s^2-141s,
  where T_n is L3652's denominator-cleared first-packet cost.
status: proved
tier: 0
depends_on: [L3650, L3652, L3660]
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:34:28Z
---

# theory/g1_tower/L3661_proportional_gap_cofactor_cancellation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3661_proportional_gap_cofactor_cancellation/_proof|_proof]]: A geometric Vandermonde cofactor isolates cancellation and its full even-content loss.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
an exact homogeneous cofactor product and a new noncancellation
argument for this combination. It uses
[[theory/g1_tower/L3660_proportional_gap_partial_taylor/_index|L3660's mixed-minor lower bounds]]
and
[[theory/g1_tower/L3652_proportional_gap_values/_index|L3652's exact complete-tail value]].

[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the same-bank affine pencil and its bilinear homogeneous clock]].

The hypothesis includes the cofinal orders $n=20(2b+1)$.
The omitted orders with $v_2(n)\ge13$ are not asserted to fail.
Complete odd content is removed as well as the stated even content;
it does not change the exact dyadic value.
The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|finite evidence]]
recomputes cofactor products and primitive order-twenty values.

## Roadmap

The stated degree reduction and value are closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives|A useful complete ordinary norm remains open]],
and the first finite tests have negative margins. This is not a
proof that every cofinal combination in this family fails.
