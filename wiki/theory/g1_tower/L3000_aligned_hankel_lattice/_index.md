---
name: theory/g1_tower/L3000_aligned_hankel_lattice
desc: |
  Aligned shifted Hankel polynomials retain ensemble nonvanishing and have
  a positive cubic saving in mean coefficient volume, without a last-minimum bound.
tags: []
sources: []
id: L3000
statement: |
  Use L1464 with d=1. For n=7b>0 and a finite nonempty integer shift set
  J with a>=-n/4, put V_a=v2(P_(n,a)(rho)), V*=max_(a in J)V_a,
  S_a=2^(V*-V_a)P_(n,a), and Lambda_(n,J)=sum_(a in J) Z S_a.
  Every Q in Lambda has degree at most n and Q(rho) in 2^V* Z_2.
  Any family Q_i in Lambda spanning its rational polynomial space has
  some Q_i(rho) nonzero. If every ||Q_i||_1<2^H, any fixed positive
  integer bank M realizing the entire tape d_j=1+ceil(j/3) satisfies
  2^V*<2^H M^n. Hence unbounded (V*-H)/n for such spanning families
  excludes that tape. For J={0,...,n}, let B_n be the square coefficient
  matrix of the S_a. There is an absolute constant C such that
  |det B_n|<=2^((n+1)V*-delta n^4+C n^3), where
  delta=55/588+25/72-(25/72-60281/823200)log2(3)>2437/1029000>0.
  This determinant bound includes det B_n=0; full rank at all orders
  and a cofinal spanning-family height bound are not asserted.
  [map: shortcut T; a sufficient construction for one fixed tape]
status: proved
tier: 0
depends_on: [L1464, L1465]
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:49:28Z
---

# theory/g1_tower/L3000_aligned_hankel_lattice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3000_aligned_hankel_lattice/_proof|_proof]]: Exact alignment preserves family nonvanishing; real translation and a
Monge coefficient bound give a positive mean-volume saving.

[[theory/g1_tower/L3000_aligned_hankel_lattice/evidence/_index|evidence/]]: Reconstructible exact coefficient lattices, seed and derivative valuations,
squarefree witnesses, local closure obstructions, and finite repair tests.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the ensemble implication and volume bound. No independent review or Lean
verification is recorded. The [evidence](evidence/_index.md) reconstructs
finite polynomial lattices and checks their transformations exactly; it
does not prove an asymptotic bound on their largest successive minimum.

**Dependency roles.** [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 supplies exact finite seed valuations and nonvanishing]],
and [[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465 supplies the sparse row operators giving a lower q-power content divisor]].
No upper bound on specialization content is used.

For the shifts `J={-n/7,...,6n/7}`, exact unimodular reductions give the
following raw integer row bounds, before individual content division:

| n | rank | V* | H with every row norm less than 2^H | V*-H |
| --- | --- | --- | --- | --- |
| 7 | 8 | 466 | 404 | 62 |
| 14 | 15 | 2940 | 2645 | 295 |
| 21 | 22 | 8948 | 8198 | 750 |
| 28 | 29 | 20036 | 18563 | 1473 |

The alternative family `J={0,...,21}` has V*=10034 and H=9258.
These are finite certificates. A small first minimum follows from the
volume bound only when B_n has full rank, and cannot replace a small
spanning family. The [research argument](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/aligned_coefficient_lattice.md)
gives explicit countermodels and keeps the all-H1 selection obligation separate.

## Roadmap

The stated volume and conditional ensemble results are proved at author
standing. The largest-successive-minimum estimate remains open.
[[theory/g1_tower/L3001_three_phase_first_jet/_index|L3001 gives a quadratic derivative loss allowing a squarefree alternative]],
whose missing construction is
[[theory/g1_tower/L3002_three_phase_squarefree_supplier/_index|L3002's short squarefree supplier]].
