---
name: theory/g1_tower/L3850_internal_boundary_entropy
desc: Correct entropy bounds for internal-node span prices and a counterexample to an absolute additive-loss bound.
tags: []
sources: []
id: L3850
statement: |
  All logarithms are base two. For a nonzero integer n, out(n) removes
  all factors of 2 and 3 from |n|. Include the negative endpoint in every
  integer zero relation, divide all coordinates by their full gcd, and put
  H=max absolute coordinate, W=product of outside parts, R=H/W, Phi=log R.
  All local three-coordinate relations used by an upper premise are nonzero.
  The statements below are algebraic; no asymptotic estimate is inferred
  from a finite check.

  Let positive weights on the internal nodes of a finite binary tree
  have normalized entropy H and mean node depth plus one c. Then c>=1,
  c>=H+1-log2(H+1)-log2(e), and c>=H/log2(3).
  The same lower bounds apply to normalized span cost for positively
  weighted adjacent gaps of an arbitrarily labeled toll tree. No absolute
  constant K gives c>=H-K: on a perfect tree of 2^L leaves, giving each
  node at depth d weight 2^(L-1-d) yields c=(L+1)/2 and
  H=(L-1)/2+log2 L. These weights admit primitive positive strict row
  realizations with a varying large source, but no fixed-source H1
  counterexample is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:35:44Z
---

# theory/g1_tower/L3850_internal_boundary_entropy

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3850_internal_boundary_entropy/_proof|_proof]]: Proof and exact scope of L3850.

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
