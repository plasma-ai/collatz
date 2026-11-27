---
name: theory/g0_cycles/L2614_literal_unit_profile_dual
desc: A literal-unit cost and shared-vertex capacity dual exclude all eligible profiles at twelve stated dyadic scales.
tags: []
sources: []
id: L2614
statement: |
  For dyadic d>=1, put M=12d=3*2^t. Let G_d have vertices the odd
  nonmultiples of three h with 7<=h<M, and edges h!=v for which
  2^ell*v=3h+1 mod M, with ell=1 iff v>h; label an edge by its least
  such positive ell. Set w(h,v)=ell-8/5-1/(2h). At maximum L let S_L
  be the SCC of L in the induced graph h<=L, Kmin=max(2,ceil((L-4d+1)/2)),
  Kmax=min(|S_L|,4d-5). For beta>=0 and rational p on S_L put
  rho_h=max(0,max_(h->v in S_L)(1-beta*w+p_h-p_v)), U=sum rho_h.
  Every simple cycle C in S_L satisfies |C|-beta*sum_C w<=U.
  A literal-unit cycle 2^e_i*Y_(i+1)=3Y_i+1 with a distinct ordered profile
  H obeying Y>=H, 2^e_i*H_(i+1)=3H_i+1 mod M, e_i=1 iff H_(i+1)>H_i,
  and Kmin<=K<=Kmax has sum_C w<0.
  For each d in {1,2,4,...,2048}, no simple graph cycle with Kmin<=K<=Kmax
  and negative w cost exists. This finite exclusion includes zero tails.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2614_literal_unit_profile_dual

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2614_literal_unit_profile_dual/_proof|_proof]]: A literal-unit cost and shared-vertex capacity dual exclude all eligible profiles at twelve stated dyadic scales.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

## Roadmap

The identities and the twelve-scale finite exclusion are closed at author standing. A uniform supplier is false for this coarse cost (L2615); the summable-error replacement L2617 has an open supplier L2618.
