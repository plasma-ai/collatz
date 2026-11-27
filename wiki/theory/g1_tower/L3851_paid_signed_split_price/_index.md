---
name: theory/g1_tower/L3851_paid_signed_split_price
desc: Exact norm and mass prices for one-column signed refunds, including the deep full-matching obstruction and its scope.
tags: []
sources: []
id: L3851
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  For positive P,t and integer M>=2, charge all three comparisons
  t=Mt+(1-M)t, X=P+Mt, P+t=X+(1-M)t. Put
  a=P/gcd(P,t), b=t/gcd(P,t), d=gcd(a,M), e=gcd(a+b,M-1), X'=a+Mb.
  The ratio of their norm product to R[P,t] is
  Q=M X'^2 out(d)^3 out(e)^3 /
    (d e(a+b)out(M)^2 out(M-1)^2 out(b)out(X')^2).
  For a=3^r u,b=1,u>1 prime to six and M=u, this equals
  u 2^(2s-v2(e))/((3^r u+1)out((u-1)/e)^2),
  s=v2(3^r+1), e=gcd(3^r+1,u-1), and is less than one when r>=2.
  This does not extend to all multipliers: r=2,u=625,M=4375 gives
  Q=40000/19691>1. Splitting distinct unit columns with
  P_i/t_i=3^r_i u_i and M_i=u_i has expanded mass
  V=z+2 sum_i(u_i-1)t_i, hence (V-z)/z<=2 sum_i 3^(-r_i).
  No comparison-height or binary-rank bound is implied by this mass bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3851_paid_signed_split_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3851_paid_signed_split_price/_proof|_proof]]: Proof and exact scope of L3851.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the hypotheses, complete prices, and finite scope. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/_index|paid-consumer argument]] explains the remaining
cofinal weighted bound and original-source obligations. Its
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/_index|executable evidence]] reconstructs the finite
witnesses and both control charts.

## Roadmap

The stated algebraic result is complete at author standing. The cofinal
weighted upper consumer and signed source-rank theorem remain open.
