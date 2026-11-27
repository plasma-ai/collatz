---
name: theory/g1_tower/L3001_three_phase_first_jet
desc: |
  An exact quadratic first-derivative loss for aligned three-phase Hankel
  polynomials makes one short squarefree polynomial a sufficient certificate.
tags: []
sources: []
id: L3001
statement: |
  Use d=1 and the polynomials and seed of L1464. For n=7b>0 and integer
  a>=-n/4, let R_(n,a)=v2(D_(n,a)(rho)). Then
  v2(D'_(n,a)(rho))=R_(n,a)-Delta_(b,a), where
  Delta_(b,a)=(17b^2+69b-8)/2+a(b+2)+phi(14b-2+a).
  For the aligned lattice Lambda_(n,{0,...,n}) of L3000, every Q satisfies
  v2(Q(rho))>=V* and v2(Q'(rho))>=V*-ell_n, with
  ell_n=89b^2+45b-4 and v2(0)=infinity. If nonzero squarefree Q_n in
  this lattice satisfy (V*-ell_n-log2(n||Q_n||_1))/n unbounded over n=7b,
  no fixed positive integer bank realizes the entire g=1 tape
  d_j=1+ceil(j/3). In particular a positive cubic saving in the norm
  of such squarefree Q_n suffices. No squarefree supply is asserted.
  [map: shortcut T; derivative is with respect to the single bank variable M]
status: proved
tier: 0
depends_on: [L1464, L3000]
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:49:28Z
---

# theory/g1_tower/L3001_three_phase_first_jet

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3001_three_phase_first_jet/_proof|_proof]]: Complete packets at order n-1 and integral Schur factors isolate the
least derivative cofactor; squarefreeness supplies a nonzero first jet.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) identifies
a unique least derivative cofactor and proves the conditional integer
exclusion. No independent review or Lean verification is recorded.

**Dependency roles.** [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 supplies the packet expansion and integer-bank seed identity]],
and [[theory/g1_tower/L3000_aligned_hankel_lattice/_index|L3000 supplies the aligned polynomial lattice and volume comparison]].
The derivative statement uses only the latter's definitions and alignment;
its conditional exclusion does not assume the volume supplies a squarefree
polynomial.

The [shared evidence](../L3000_aligned_hankel_lattice/evidence/_index.md)
checks the derivative identity on 119 primitive polynomials, including
both controls, and squarefreeness of 119 finite reduced outputs. Pointwise
derivative divisibility does not imply differentiation preserves the lattice
at that loss: the exact exponent required at n=7 in the tested shifted family
is 174, exceeding its pointwise loss 120. The proof and
[research account](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice.md)
state this distinction and a generic countermodel to squarefree supply.

## Roadmap

The derivative identity and implication are closed at author standing.
[[theory/g1_tower/L3002_three_phase_squarefree_supplier/_index|L3002 isolates the missing short squarefree construction]].
The full L527 selection problem remains separate.
