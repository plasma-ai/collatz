---
name: theory/g1_tower/L3002_three_phase_squarefree_supplier
desc: |
  Open short squarefree supplier in the aligned three-phase coefficient
  lattice, sufficient for fixed-tape exclusion through a first-jet bound.
tags: []
sources: []
id: L3002
statement: |
  For n=7b>0 use Lambda_n=Lambda_(n,{0,...,n}) and V* from L3000,
  and ell_n=89b^2+45b-4. Is the supremum of
  (V*-ell_n-log2(n||Q||_1))/n infinite over all such n and all nonzero
  squarefree Q in Lambda_n? Squarefree means gcd(Q,Q')=1 over Q;
  nonzero constants are allowed. By L3001 this is sufficient to exclude
  a positive integer realizing the entire g=1 tape d_j=1+ceil(j/3).
  No converse, equivalence to L1467 or L527, or certified strict weakness
  is asserted. [map: shortcut T; the supplier remains open]
status: open
depends_on: [L3000, L3001]
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:49:28Z
---

# theory/g1_tower/L3002_three_phase_squarefree_supplier

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. [[theory/g1_tower/L3000_aligned_hankel_lattice/_index|L3000 defines the aligned lattice and proves a mean-volume saving]],
while [[theory/g1_tower/L3001_three_phase_first_jet/_index|L3001 gives the quadratic derivative loss and the conditional exclusion]].
Neither proves the displayed supremum infinite.

A sufficient stronger construction would give nonzero squarefree Q_n
with `log2||Q_n||_1<=V*-epsilon n^3+O(n^2)` on a cofinal sequence for
some epsilon>0. If B_n has full rank, its volume bound gives an arbitrary
short nonzero polynomial; it does not control repeated roots. Exact
squarefreeness tests on finite reduced rows are diagnostics only.

The [research sketch](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice.md)
states the live multiplicity gap and an alternative largest-successive-minimum
construction. L1467's fixed Hankel supplier remains open independently.
The all-H1 selection required to apply any construction to L527 is separate.

## Roadmap

- [ ] Prove a multiplicity-avoidance estimate for short vectors in this
  specific lattice, retaining the stated norm margin.
- [ ] If using the volume consequence, establish full rank on a cofinal
  sequence, or supply the short polynomials by another argument.
- [ ] Establish an orbit-selected construction before extending the result
  beyond this fixed depth tape.
