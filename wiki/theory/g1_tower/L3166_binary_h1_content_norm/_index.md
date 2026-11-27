---
name: theory/g1_tower/L3166_binary_h1_content_norm
desc: |
  A recursive nonperiodic H1 calibration has quadratic natural 3-content, zero weighted 3-content, and an explicit cubic norm cost.
tags: []
sources: []
id: L3166
statement: |
  There is a deterministic binary sequence beta with every leading matrix
  (beta_(i+j+1)) and (2beta_(i+j+2)-1) nonsingular over F3. Put b_0=0,
  b_j=1-beta_j, d_j=4j+5+b_j, and g_j=1. This is a nonperiodic formal H1
  tape. With its original coordinates S,T,E and v_j=(3^S_j X+E_j)/2^S_j,
  det(v_(i+j)) has exact coefficient 3-valuation 4(n-2)^2+5(n-2) for n>=2.
  For every integer r>=1, F_(r,n)=det(2^(rk(k-1)-b_k) v_k), k=i+j,
  has zero 3-content and exact value valuation n[r(n-1)^2+(5-r)(n-1)].
  For r>=2 it has degree n and full norm between 3^(-n)2^L and 2^n2^L,
  where L=sum_(i<n)[r(2i)(2i-1)-b_(2i)+log2(3/2)S_(2i)]. Its primitive
  margin is log2 C-[(r+8log2(3/2))/3]n^3+O_r(n^2), with C its full odd
  content. For any strictly convex integer coefficient clock Z, the analogous
  margin is at most log2 C_Z-[(8/3)log2 3-11/6]n^3+O(n^2), uniformly in Z.
  No all-prime content bound or positive integer realizer is asserted.
status: proved
tier: 0
depends_on: [L3165]
created: 2026-10-26T12:10:00Z
updated: 2026-10-26T12:14:41Z
---

# theory/g1_tower/L3166_binary_h1_content_norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3166_binary_h1_content_norm/_proof|_proof]]: Recursive binary construction, exact coefficient content, full norm estimates, and the remaining arithmetic-content rate.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) has not been independently reviewed or formally verified.

**Dependency roles.** [[theory/g1_tower/L3165_weighted_convex_clock/_index|L3165 supplies the exact weighted value and dyadic normalization interface]]. The binary construction, exact 3-content, full ordinary norm, and adaptive-clock cost are proved here.

**How to verify.** Read the proof and run the [[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/evidence/_index|shared exact evidence]] from the repository root as documented there. Finite checks do not prove an asymptotic supplier.

## Roadmap

The stated calibration and cost formulas are proved at author standing. The
uncontrolled odd content and arbitrary-H1 selection are separate gaps in the
[[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/_index|whole-target sketch and remaining suppliers]]. [[theory/g1_tower/L3167_odd_entry_term_lattice/_index|L3167 replaces a single polynomial by an explicit coefficient lattice]]; its lattice index is not the content of one determinant.
