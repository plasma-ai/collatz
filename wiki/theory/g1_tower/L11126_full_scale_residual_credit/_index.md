---
name: theory/g1_tower/L11126_full_scale_residual_credit
desc: An actual native head circuit gives certified negative signed residual credit at unit scale while its complete return mass still increases.
tags: []
sources: []
id: L11126
statement: |
  For the positive shortcut orbit starting at 97, let v_t=x_t+1,
  w=s chi(3/2), R_N=(1-w)sum_(t<N)s^t chi(v_t/v_0), and
  M(P)=integral log(1+|P|^2). Its independent characters
  z=s^4 chi(v_4/v_0), a=s^2 chi(v_2/v_0), b=s^8 chi(v_8/v_0)
  give B=R_9=(1-w^2)(1+a)+(1-w^4)z+(1-w)b and
  R_14=B+w z^2(1-w^5). For an additional independent unit phase e,
  write I=B+e(1-w^5). Then M(R_14)-M(I)<-1/50, whereas
  M(R_14)-M(R_9)>7/50. These are complete residual masses at unit scale;
  the independent phase is only a conditional comparison, not another
  source. The result gives no cumulative H1 upper estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:08:39Z
---

# theory/g1_tower/L11126_full_scale_residual_credit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11126_full_scale_residual_credit/_proof|_proof]]: An actual native head circuit gives certified negative signed residual credit at unit scale while its complete return mass still increases.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review,
formal verification, or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|The complete residual construction]] explains the use and
limits of this result. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/_index|Its executable evidence]]
rebuilds the relevant finite witnesses and retains every endpoint. The infinite
statements rest on the written proof, not on a finite search.

## Roadmap

The stated result is proved. The cofinal upper estimate for the cumulative
signed price under all-level H1 at one original integer remains open.
