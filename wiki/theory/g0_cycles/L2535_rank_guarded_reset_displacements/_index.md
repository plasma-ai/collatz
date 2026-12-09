---
name: theory/g0_cycles/L2535_rank_guarded_reset_displacements
desc: "A source-height bound turns reset displacements into literal full-conductor maximum descent, conditional on one joint modular sum."
tags: []
sources: []
id: L2535
statement: |
  Let u=V_(r_1)...V_(r_N) be primitive, with V_r=(1,1)(2,1)^(r-1)(3),
  r_i>=1, R=sum r_i, K=2R+N, A=3R+2N and D=2^A-3^K>0. Put
  G=gcd(D,rho_u), P=(1,2), E=(2), w=P^r_1 E...P^r_N E, c=9/8.
  In the positive rational w-cycle let Y_i be its phase immediately
  before E_i plus five, and Y_max=max Y_i. Put T_i=sum_(j<=i) r_j and
  B_i=2^(3T_i+2(i-1))*3^(2(R-T_i)+N-i), for 1<=i<=N.
  Choose nonnegative integer displacements d_i, cyclically indexed,
  satisfying t_i=r_i+d_i-d_(i-1)>=0 and c^d_i Y_i<(7/6)Y_max.
  The target v=P^t_1 E...P^t_N E preserves the source conductor exactly
  in the divisibility sense q_v|q_u if and only if
  sum_i B_i*(8/9)^d_i=0 mod G, with inverses taken modulo G.
  Whenever this condition holds, v is a positive literal cycle with
  all phases above one, the same K,A, and strictly smaller maximum than u.
  Hence its original primitive rank (odd period, maximum) is lower;
  an ordinary source gives an ordinary target. For d_i in {0,1} the
  height and nonnegative-run conditions hold automatically, the sum
  condition becomes sum_(d_i=1) B_i=2 sum_i B_i mod G, and
  M_v+7 <= (27/28)(M_u+7).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2535_rank_guarded_reset_displacements

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/_proof|_proof]]: Positive centered return equations give a height guard and an exact full-conductor sum for cyclic reset movements.

[[theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/_index|evidence/]]: Exact cyclic identities, joint modular counts, height certificates and full literal returns for retained reset displacements.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves the full conditional criterion, including
the cyclic seam, all target edges and the maximum comparison.
Nonvanishing of the permitted joint count is not asserted here.

The [[theory/g0_cycles/L2536_height_guarded_placement_count/_index|open count statement]]
asks whether a qualifying displacement always exists. Its finite
tests include mixed $V_1,V_2,V_r$ sources with coprime primitive
totals. They contain no ordinary nontrivial unit-forcing source.

**Verification.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2535_rank_guarded_reset_displacements/evidence/main.py`.
This checks exact identities and complete modular counts on retained
inputs, literal returns, conductor divisibility and the original rank.
It supplements the all-parameter proof and supplies no independent tier.

## Consequence for the construction

Rank control can be built into the permitted choices before solving
the conductor congruence. One-reset displacements need no source
height calculation beyond the universal factor $27/28$. Larger
displacements use the actual source's height margin; their choices
must satisfy the cyclic nonnegative-run constraints as well as one
congruence modulo all of $G$.

The [[research/g0_cycles/higher_support_literal_descent/joint_placements|joint-placement analysis]]
gives exact failures of smaller dictionaries and their tested repairs.
Arbitrary-source coverage and the whole cycle statement remain open.

## Roadmap

The stated conditional descent criterion is closed at author standing (tier 0; no independent review or Lean formalization). Proving nonvanishing of the permitted joint modular count in [[theory/g0_cycles/L2536_height_guarded_placement_count/_index|L2536]] and covering arbitrary ordinary sources in [[research/g0_cycles/higher_support_literal_descent/joint_placements|the joint-placement analysis]] remain open.
