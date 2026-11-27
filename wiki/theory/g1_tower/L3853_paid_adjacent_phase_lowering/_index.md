---
name: theory/g1_tower/L3853_paid_adjacent_phase_lowering
desc: A signed two-column phase decrease with unchanged complete gcd and height and an exact residual coefficient price.
tags: []
sources: []
id: L3853
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  Let P be a positive original prefix, t,s its next positive tolls,
  h>=1, M=P/(3^h t) an integer >=1, and K=(P+t)/(3^h s) an integer >=2.
  Replace t,s by L=-Mt+Ks=t/3^h, (1+M)t, (1-K)s, retaining all other
  original leaves. The integer column vectors (-M,K),(1+M,0),(0,1-K)
  sum to one in each original column and leave the source unsplit.
  The complete full gcd g and endpoint height are unchanged, and
  R_new/R_old=1/(out(t/g)out(M+1)out(K-1)).
  The expanded column mass is
  V=z+2P/3^h+2((P+t)/3^h-s), so (V-z)/z<=4/3^h.
  The central comparison is a scalar copy of the old P+t comparison.
  No disjoint-support or global-rank theorem is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3853_paid_adjacent_phase_lowering

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3853_paid_adjacent_phase_lowering/_proof|_proof]]: Proof and exact scope of L3853.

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
