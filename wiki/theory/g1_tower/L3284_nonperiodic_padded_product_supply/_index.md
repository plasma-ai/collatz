---
name: theory/g1_tower/L3284_nonperiodic_padded_product_supply
desc: |
  Aligned affine products give fixed-degree short supply with exact jet
  bounds on spaced nonperiodic samples, retaining every integer root.
tags: []
sources: []
id: L3284
statement: |
  Let rho be in Z_2, let L_j(X)=A_j X+B_j have integer coefficients
  with A_j odd, and suppose v2(L_j(rho))=T_j, j=0,...,68.
  Assume T_(j+1)-T_j>=13 and T_(j+1)<=5 T_j/3 throughout this window.
  Set P_0=L_63^64 and P_r=L_(r-1)^r L_(63+r)^(64-r) for r=1,...,5.
  Write W_r=v2(P_r(rho)), V=max_r W_r, U=T_68, and
  G=sum_(r=0)^5 Z 2^(V-W_r) P_r + 2^V Z[X]_(degree<=64).
  Then G has power-of-two index, and contains two Q-linearly independent
  integer polynomials p,q of degree at most 64 with
  max(log2||p||_1,log2||q||_1)<=V-(1+137/12500)U+8.
  Every Q in G satisfies v2(H_k(Q)(rho))>=max(0,V-kU), 0<=k<=64,
  where H_k is the kth Hasse derivative. Every infinite positive-integer
  shortcut orbit for 3x+1 or 3x-1 admits cofinal windows of odd-state
  affine forms satisfying these clock hypotheses, in one fixed integer
  parameter of odd coefficient, with U tending to infinity.
  The construction gives no integer-root escape: in particular it
  applies to positive cyclic controls and preserves their roots.
status: proved
tier: 0
depends_on: [L3164]
created: 2026-10-26T14:20:00Z
updated: 2026-10-26T14:44:52Z
---

# theory/g1_tower/L3284_nonperiodic_padded_product_supply

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/_proof|_proof]]: Exact rotation-product jets and a strict Monge minor give short supply;
positive-orbit clock growth provides the required nonperiodic windows.

[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/_index|evidence/]]: Exact affine cocycles, Taylor minors and padded-lattice transformations
retain the seed-seven bank and multiplier/sign cyclic controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
self-contained apart from L3164's elementary lattice-counting lemma.
No independent review, Lean proof, or whole-pillar conclusion is recorded.

The affine products are determinant permutation terms: the permutation
`pi_r(i)=63-i+r modulo 64` gives r copies of index r-1 and 64-r
copies of index 63+r. They are individually aligned and then padded.
This is a larger-family replacement for the periodic Hankel construction,
not a statement about the original aligned Hankel lattice or L3002.

For a fixed integer bank M, a squarefree common gcd of the two short
polynomials would let L3164 produce a bounded squarefree pencil.
The value and first-jet margins would then contradict integrality as
U tends to infinity. Such arithmetic escape on H1 remains unproved.
It is false on the retained cyclic controls, where every sufficiently
short polynomial has a repeated root at the same M.

This closes a volume-and-jet transfer component of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|one-bank sketch]]
for this replacement family, including arbitrary intervening shallow
bursts. H1 is not needed for short supply; it would have to enter the
remaining escape argument. No strict weakness relative to L527 is
asserted, and this is not a certified keystone.

## Roadmap

The short-supply and sampling assertions are closed at author standing.
Short integer-root escape under H1 remains open. The first-jet pair is
always evaluated at the same fixed bank, including the bank-one root
associated with the original seed seven.
