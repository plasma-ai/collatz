---
name: theory/g1_tower/L3854_nonresonant_phase_gate
desc: The exact carry price for a partial phase shift, its sublinear nonresonant budget, and an explicit resonant exception.
tags: []
sources: []
id: L3854
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  Let P/t=3^d u, u positive and prime to six, k=v2(3^d u+1),
  1<=h<d and M=3^(d-h)u. Set e_plus=v2(3^h-1), e_minus=v2(3^h+1).
  If k>max(e_plus,e_minus), then
  R[-M,M+1]=2^e_plus/u<=4h/u and
  R[M,1-M]=2^e_minus M/(u(M-1))<=6/u.
  For r=o(N) such operations with sum h_i=O(N), the sum of the
  positive parts of these new split functionals is o(N).
  No bound on scaled old comparisons or residual recombinations follows.
  Nonresonance cannot be omitted: for k>=3, h=2^(k-2) times an odd
  integer, and r>=1 with K=2*3^(r-1)>k, put
  u=(2^K-1)/3^r and d=h+r. Then v2(3^d u+1)=k but v2(M+1)=K.
  This family varies its source and is not an H1 construction.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3854_nonresonant_phase_gate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3854_nonresonant_phase_gate/_proof|_proof]]: Proof and exact scope of L3854.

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
