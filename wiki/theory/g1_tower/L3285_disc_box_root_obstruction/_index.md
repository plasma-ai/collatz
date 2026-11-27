---
name: theory/g1_tower/L3285_disc_box_root_obstruction
desc: |
  An explicit integral Taylor basis gives the exact disc-box index and
  local root threshold; large least residues alone do not supply
  short squarefree polynomials.
tags: []
sources: []
id: L3285
statement: |
  For n>=1, V>=0, U>=1 integral and rho in Z_2, let B_n(rho;V,U)
  consist of Q in Z[X], degree at most n, with
  v2(H_k Q(rho))>=max(0,V-kU) for 0<=k<=n, where H_k is the kth
  Hasse derivative. This lattice depends only on rho modulo 2^U.
  For every integer N congruent to rho modulo 2^U it has the basis
  2^max(0,V-kU)(X-N)^k, k=0,...,n, and index
  2^sum_(k=0)^n max(0,V-kU). Every Q in it with
  ||Q||_1<2^(V-U)/(n max(1,abs(N))^n) is divisible by (X-N)^2.
  If rho=r/s in lowest terms, s positive and odd, every nonzero
  squarefree Q in this lattice satisfies
  ||Q||_1>=2^(V-U)/(n max(abs(r),s)^n).
  In particular the full-rank boxes B_4(-1/3;3U,U) have unbounded
  least nonnegative center residues and two independent polynomials
  of norm 16*2^U, but no nonzero squarefree polynomial of norm
  less than 2^(2U)/324. These are local lattice assertions, not an
  obstruction to every H1-specific construction or a tape-exclusion theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:55:00Z
updated: 2026-10-26T16:05:19Z
---

# theory/g1_tower/L3285_disc_box_root_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3285_disc_box_root_obstruction/_proof|_proof]]: Hasse translation and integer evaluation prove the local basis and
multiplicity threshold, with an explicit rational-center counterexample.

[[theory/g1_tower/L3285_disc_box_root_obstruction/evidence/_index|evidence/]]: Exact disc bases, rational-center controls and overlapping product
lattices, including a cyclic prefix extended by a formal H1 tail.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and self-contained. No independent review or whole-pillar
conclusion is asserted. The [evidence](evidence/_index.md) reconstructs
the box basis and finite overlapping-window examples, including the
seed-seven, sign and multiplier controls.

The root threshold applies to every sublattice of the box. It does not
identify that sublattice with the box, determine its short subspace,
or exclude an arithmetic theorem using additional hypotheses to prove
root escape. In a contradiction proof under an integer H1 hypothesis,
such an escape theorem would conflict with the root threshold exactly
as intended. It remains unproved.

[[theory/g1_tower/L3284_nonperiodic_padded_product_supply/_index|L3284's fixed-degree product lattices satisfy these jet inequalities]].
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/cross_window_escape|cross-window argument]]
keeps their same-bank transport, finite diagnostics and cofinal gap
separate. The rational example here is an abstract box counterexample,
not a claim that its center realizes an H1 tape.

## Roadmap

The stated local assertions are proved at author standing. They give no
cofinal squarefree supplier for the actual aligned lattices; that
arithmetic question remains open.
